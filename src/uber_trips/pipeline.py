"""The end-to-end study as a **Pipeline** of stages.

reference -> load -> clean -> seasonality -> analyse -> chart -> write. Each
stage reads and extends a
shared `StudyState`, so the notebook can run the stages one by one and
inspect the state in between, while the CLI runs them all.
"""

from __future__ import annotations

import logging
from abc import ABC, abstractmethod
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path

import polars as pl

from uber_trips.analyses.base import Analysis, AnalysisContext, AnalysisResult
from uber_trips.charts import ChartRenderer, save
from uber_trips.cleaning import CleaningPipeline, CleanResult
from uber_trips.months import Month
from uber_trips.report import Report, ReportWriter
from uber_trips.seasonality import MonthReader
from uber_trips.sources import TripSource
from uber_trips.zones import ZoneShape

log = logging.getLogger(__name__)


@dataclass
class StudyState:
    source: TripSource
    month: Month
    out_dir: Path
    zones: pl.DataFrame | None = None
    shapes: list[ZoneShape] | None = None
    raw: pl.LazyFrame | None = None
    clean: CleanResult | None = None
    monthly: pl.DataFrame | None = None
    results: list[AnalysisResult] = field(default_factory=list)
    charts: dict[str, Path] = field(default_factory=dict)
    report: Report | None = None
    outputs: list[Path] = field(default_factory=list)

    def require_clean(self) -> CleanResult:
        if self.clean is None:
            raise RuntimeError("the clean stage has not run")
        return self.clean


class Stage(ABC):
    name: str

    @abstractmethod
    def __call__(self, state: StudyState) -> None: ...


class ReferenceStage(Stage):
    """Loads the taxi-zone lookup and shapes (fetching them first when allowed).

    Analyses and maps that need them report themselves unavailable when the
    files are missing, so this stage never fails the study.
    """

    name = "reference"

    def __init__(
        self,
        fetch: Callable[[], None] | None,
        lookup: Callable[[], pl.DataFrame | None],
        shapes: Callable[[], list[ZoneShape] | None],
    ) -> None:
        self._fetch = fetch
        self._lookup = lookup
        self._shapes = shapes

    def __call__(self, state: StudyState) -> None:
        if self._fetch is not None:
            try:
                self._fetch()
            except OSError as error:  # offline or CDN refusal: fall back to local files
                log.warning("could not fetch zone files (%s); using what is on disk", error)
        state.zones = self._lookup()
        state.shapes = self._shapes()


class LoadStage(Stage):
    name = "load"

    def __init__(self, reader: MonthReader) -> None:
        self._reader = reader

    def __call__(self, state: StudyState) -> None:
        state.raw = state.source.adapt(self._reader.open(state.source, state.month))


class CleanStage(Stage):
    name = "clean"

    def __init__(self, pipeline_for: Callable[[Month], CleaningPipeline]) -> None:
        self._pipeline_for = pipeline_for

    def __call__(self, state: StudyState) -> None:
        if state.raw is None:
            raise RuntimeError("the load stage has not run")
        state.clean = self._pipeline_for(state.month).run(state.raw)


class SeasonalityStage(Stage):
    """Collects the month-level frame; optional, the trend is skipped without it."""

    name = "seasonality"

    def __init__(self, collect: Callable[[TripSource, Month], pl.DataFrame | None]) -> None:
        self._collect = collect

    def __call__(self, state: StudyState) -> None:
        state.monthly = self._collect(state.source, state.month)


class AnalyseStage(Stage):
    name = "analyse"

    def __init__(self, analyses: Sequence[Analysis]) -> None:
        self._analyses = list(analyses)

    def __call__(self, state: StudyState) -> None:
        context = AnalysisContext(
            source_label=state.source.label,
            capabilities=state.source.capabilities,
            fare_definition=state.source.fare_definition,
            zones=state.zones,
            monthly=state.monthly,
        )
        frame = state.require_clean().frame
        state.results = [analysis.run(frame, context) for analysis in self._analyses]


class ChartStage(Stage):
    name = "chart"

    def __init__(
        self, renderers_for: Callable[[Sequence[ZoneShape] | None], Mapping[str, ChartRenderer]]
    ) -> None:
        self._renderers_for = renderers_for

    def __call__(self, state: StudyState) -> None:
        renderers = self._renderers_for(state.shapes)
        for result in state.results:
            renderer = renderers.get(result.key)
            if renderer is None or not result.available or result.table.is_empty():
                continue
            figure = renderer.render(result, f"{state.source.label}, {state.month}")
            state.charts[result.key] = save(figure, state.out_dir / "charts" / f"{result.key}.png")


class WriteStage(Stage):
    name = "write"

    def __init__(self, writers: Sequence[ReportWriter]) -> None:
        self._writers = list(writers)

    def __call__(self, state: StudyState) -> None:
        clean = state.require_clean()
        state.report = Report(
            source_label=state.source.label,
            period=str(state.month),
            rows_in=clean.rows_in,
            rows_out=clean.rows_out,
            cleaning=clean.steps,
            results=tuple(state.results),
            charts=dict(state.charts),
        )
        state.outputs = [w.write(state.report, state.out_dir) for w in self._writers]


class StudyPipeline:
    """Pipeline: runs the stages in order over one shared state."""

    def __init__(self, stages: Sequence[Stage]) -> None:
        self.stages = list(stages)

    def run(self, state: StudyState) -> StudyState:
        for stage in self.stages:
            log.info("stage %s", stage.name)
            stage(state)
        return state
