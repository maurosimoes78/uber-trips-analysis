from __future__ import annotations

from pathlib import Path

import polars as pl
import pytest

from uber_trips.analyses.base import AnalysisContext
from uber_trips.analyses.seasonal import MonthlyTrend
from uber_trips.cleaning import RULES_VERSION
from uber_trips.download import Downloader
from uber_trips.months import Month
from uber_trips.paths import DataPaths
from uber_trips.seasonality import (
    DownloadingReader,
    LocalReader,
    MonthReader,
    collect_monthly,
    with_retries,
)
from uber_trips.sources import TripSource, default_source_factory

from .conftest import MONTH


def test_collect_monthly_one_row_per_month_and_caches(
    synthetic_data: DataPaths, tmp_path: Path
) -> None:
    uber = default_source_factory().create("uber")
    months = MONTH.trailing(3)
    monthly = collect_monthly(uber, months, LocalReader(synthetic_data.raw), tmp_path)
    assert monthly["month"].to_list() == [str(m) for m in months]
    assert (monthly["trips_per_day"] * monthly["days"] - monthly["trips"]).abs().max() < 1e-6
    assert sorted(p.name for p in tmp_path.iterdir()) == [
        f"monthly_uber_{m}_rules{RULES_VERSION}.parquet" for m in months
    ]

    class Exploding(MonthReader):
        def open(self, source: TripSource, month: Month) -> pl.LazyFrame:
            raise AssertionError("cache should have been used")

    assert collect_monthly(uber, months, Exploding(), tmp_path).equals(monthly)


def test_with_retries_backs_off_then_succeeds() -> None:
    delays: list[float] = []
    outcomes: list[Exception | pl.DataFrame] = [
        OSError("403"),
        OSError("403"),
        pl.DataFrame({"ok": [1]}),
    ]
    calls = iter(outcomes)

    def task() -> pl.DataFrame:
        outcome = next(calls)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    result = with_retries(task, attempts=3, backoff_s=1.0, sleep=delays.append)
    assert result["ok"].item() == 1
    assert delays == [1.0, 2.0]


def test_with_retries_gives_up() -> None:
    def task() -> pl.DataFrame:
        raise OSError("still blocked")

    with pytest.raises(OSError, match="still blocked"):
        with_retries(task, attempts=2, backoff_s=0.0, sleep=lambda _: None)


def test_downloading_reader_deletes_only_what_it_fetched(
    synthetic_data: DataPaths, tmp_path: Path
) -> None:
    uber = default_source_factory().create("uber")
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    existing = MONTH.shift(-1)
    (raw_dir / uber.file_name(existing)).write_bytes(
        (synthetic_data.raw / uber.file_name(existing)).read_bytes()
    )

    class CopyingDownloader(Downloader):
        def trips(self, source: TripSource, month: Month, *, force: bool = False) -> Path:
            target = self.trip_file(source, month)
            target.write_bytes((synthetic_data.raw / source.file_name(month)).read_bytes())
            return target

    reader = DownloadingReader(CopyingDownloader(DataPaths(tmp_path)))
    for month in (existing, MONTH):
        reader.open(uber, month).collect()
        reader.release(uber, month)
    assert (raw_dir / uber.file_name(existing)).exists()
    assert not (raw_dir / uber.file_name(MONTH)).exists()


def test_monthly_trend() -> None:
    monthly = pl.DataFrame(
        {"month": ["2026-02", "2026-01"], "trips_per_day": [150.0, 50.0], "fare_mean": [20.0, 25.0]}
    )
    context = AnalysisContext("Test", frozenset(), monthly=monthly)
    result = MonthlyTrend().run(pl.DataFrame(), context)
    assert result.table["month"].to_list() == ["2026-01", "2026-02"]
    assert result.headline["peak_month"] == "2026-02"
    assert result.headline["peak_demand_index"] == 1.5
    assert result.headline["fare_mean_low_month"] == "2026-02"
    assert result.headline["fare_mean_high"] == 25.0


def test_monthly_trend_needs_two_months() -> None:
    context = AnalysisContext("Test", frozenset(), monthly=None)
    result = MonthlyTrend().run(pl.DataFrame(), context)
    assert not result.available
    assert "--season-months" in result.note
