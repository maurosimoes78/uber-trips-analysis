"""Composition root: the one place where the concrete parts are chosen and wired.

The CLI and the notebook both build their study here, so they always run
the same analyses with the same rules.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import polars as pl

from uber_trips.analyses import default_analyses
from uber_trips.charts import default_renderers
from uber_trips.cleaning import default_pipeline
from uber_trips.download import Downloader
from uber_trips.months import Month
from uber_trips.paths import DataPaths
from uber_trips.pipeline import (
    AnalyseStage,
    ChartStage,
    CleanStage,
    LoadStage,
    ReferenceStage,
    SeasonalityStage,
    StudyPipeline,
    StudyState,
    WriteStage,
)
from uber_trips.report import HtmlDashboardWriter, JsonSummaryWriter, MarkdownWriter
from uber_trips.seasonality import (
    DownloadingReader,
    LocalReader,
    MonthReader,
    collect_monthly,
)
from uber_trips.sources import SourceFactory, TripSource, default_source_factory
from uber_trips.zones import load_lookup, load_shapes


@dataclass(frozen=True)
class StudyOptions:
    source: str = "uber"
    #: Months of history for the seasonality view (0 or 1 disables it).
    season_months: int = 0
    #: Analyse a random fraction of the cleaned trips (quick runs).
    sample_fraction: float | None = None
    #: Fetch missing files; when False, only files already on disk are used.
    download: bool = True
    #: Keep the raw files fetched only for the seasonality view.
    keep_season_raw: bool = False


def build_study(
    options: StudyOptions,
    paths: DataPaths,
    sources: SourceFactory | None = None,
) -> tuple[TripSource, StudyPipeline]:
    source = (sources or default_source_factory()).create(options.source)
    downloader = Downloader(paths)

    def reader(keep: bool) -> MonthReader:
        if options.download:
            return DownloadingReader(downloader, keep=keep)
        return LocalReader(paths.raw)

    def monthly(src: TripSource, month: Month) -> pl.DataFrame | None:
        if options.season_months < 2:
            return None
        months = month.trailing(options.season_months)
        return collect_monthly(src, months, reader(options.keep_season_raw), paths.cache)

    pipeline = StudyPipeline(
        [
            ReferenceStage(
                downloader.zones if options.download else None,
                lambda: load_lookup(paths.zone_lookup) if paths.zone_lookup.exists() else None,
                lambda: load_shapes(paths.zone_shapes) if paths.zone_shapes.exists() else None,
            ),
            LoadStage(reader(keep=True)),
            CleanStage(lambda m: default_pipeline(m.start, m.end, options.sample_fraction)),
            SeasonalityStage(monthly),
            AnalyseStage(default_analyses()),
            ChartStage(default_renderers),
            WriteStage([JsonSummaryWriter(), MarkdownWriter(), HtmlDashboardWriter()]),
        ]
    )
    return source, pipeline


def run_study(options: StudyOptions, month: Month, paths: DataPaths, out_dir: Path) -> StudyState:
    source, pipeline = build_study(options, paths)
    return pipeline.run(StudyState(source=source, month=month, out_dir=out_dir))
