"""Month-by-month aggregates for the seasonality view.

Seasonality only needs a few columns per month, so each month is reduced to
a single row and cached; the raw file can be discarded right after. Months
already on disk are read in place.

Reading column chunks straight from the CDN with HTTP range requests looks
attractive, but a year of files means thousands of requests and the TLC CDN
starts answering 403 to bursts, so whole-file downloads (one request each)
are the robust default.
"""

from __future__ import annotations

import logging
import time
from abc import ABC, abstractmethod
from collections.abc import Callable, Sequence
from functools import partial
from pathlib import Path

import polars as pl

from uber_trips import schema as s
from uber_trips.cleaning import RULES_VERSION, default_pipeline
from uber_trips.download import Downloader
from uber_trips.months import Month
from uber_trips.sources import TripSource

log = logging.getLogger(__name__)

MONTH = "month"


class MonthReader(ABC):
    """Strategy for getting at one month of raw records."""

    @abstractmethod
    def open(self, source: TripSource, month: Month) -> pl.LazyFrame: ...

    def release(self, source: TripSource, month: Month) -> None:  # noqa: B027 - optional hook
        """Hook called once the month is aggregated; nothing to do by default."""


class LocalReader(MonthReader):
    """Reads files already in the raw directory (no network)."""

    def __init__(self, raw_dir: Path) -> None:
        self._raw_dir = raw_dir

    def open(self, source: TripSource, month: Month) -> pl.LazyFrame:
        return pl.scan_parquet(self._raw_dir / source.file_name(month))


class DownloadingReader(MonthReader):
    """Downloads missing months; deletes the ones it fetched unless `keep`."""

    def __init__(self, downloader: Downloader, keep: bool = False) -> None:
        self._downloader = downloader
        self._keep = keep
        self._fetched: set[Path] = set()

    def open(self, source: TripSource, month: Month) -> pl.LazyFrame:
        target = self._downloader.trip_file(source, month)
        if not target.exists():
            self._downloader.trips(source, month)
            self._fetched.add(target)
        return pl.scan_parquet(target)

    def release(self, source: TripSource, month: Month) -> None:
        target = self._downloader.trip_file(source, month)
        if not self._keep and target in self._fetched:
            target.unlink(missing_ok=True)
            self._fetched.discard(target)


def aggregate_month(source: TripSource, month: Month, reader: MonthReader) -> pl.DataFrame:
    # Same cleaning rules as the monthly report, so the current month's row
    # matches the report's own figures.
    columns = (s.PICKUP_AT, s.DROPOFF_AT, s.REQUEST_AT, s.FARE, s.DISTANCE_MI)
    trips = source.adapt(reader.open(source, month)).select(columns)
    return (
        default_pipeline(month.start, month.end)
        .apply(trips)
        .select(
            pl.lit(str(month)).alias(MONTH),
            pl.len().alias("trips"),
            pl.col(s.PICKUP_AT).dt.date().n_unique().alias("days"),
            pl.col(s.FARE).mean().alias("fare_mean"),
            pl.col(s.DISTANCE_MI).mean().alias("distance_mean_mi"),
        )
        .with_columns((pl.col("trips") / pl.col("days")).alias("trips_per_day"))
        .collect()
    )


def with_retries(
    task: Callable[[], pl.DataFrame],
    attempts: int = 4,
    backoff_s: float = 10.0,
    sleep: Callable[[float], None] = time.sleep,
) -> pl.DataFrame:
    """Retry transient network failures with exponential backoff."""
    for attempt in range(1, attempts + 1):
        try:
            return task()
        except OSError as error:  # requests and polars I/O errors are OSError subclasses
            if attempt == attempts:
                raise
            delay = backoff_s * 2 ** (attempt - 1)
            log.warning("attempt %d failed (%s); retrying in %.0fs", attempt, error, delay)
            sleep(delay)
    raise AssertionError("unreachable")


def collect_monthly(
    source: TripSource,
    months: Sequence[Month],
    reader: MonthReader,
    cache_dir: Path | None,
    retry: Callable[[Callable[[], pl.DataFrame]], pl.DataFrame] = with_retries,
) -> pl.DataFrame:
    """One row per month; each month is cached once computed (past months never change)."""
    rows = []
    for month in months:
        name = f"monthly_{source.key}_{month}_rules{RULES_VERSION}.parquet"
        cached = cache_dir / name if cache_dir else None
        if cached is not None and cached.exists():
            rows.append(pl.read_parquet(cached))
            continue
        log.info("aggregating %s %s", source.key, month)
        try:
            row = retry(partial(aggregate_month, source, month, reader))
        finally:
            reader.release(source, month)
        if cached is not None:
            cached.parent.mkdir(parents=True, exist_ok=True)
            row.write_parquet(cached)
        rows.append(row)
    return pl.concat(rows).sort(MONTH)
