"""Cleaning as a **Pipeline** of small, independent steps.

Each step is one rule with one reason to change (SRP). The pipeline runs
them in order and records how many rows each one removed, so the report can
say exactly what was dropped and why instead of hiding it.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime

import polars as pl

from uber_trips import schema as s


class CleaningStep(ABC):
    """One rule of the pipeline (a Strategy for transforming the frame)."""

    name: str
    description: str

    @abstractmethod
    def apply(self, frame: pl.LazyFrame) -> pl.LazyFrame: ...


class FilterStep(CleaningStep):
    """Template Method: a step that keeps the rows matching `_predicate`."""

    def apply(self, frame: pl.LazyFrame) -> pl.LazyFrame:
        return frame.filter(self._predicate())

    @abstractmethod
    def _predicate(self) -> pl.Expr: ...


class DeriveColumns(CleaningStep):
    """Adds duration, wait time and calendar columns used by the analyses."""

    name = "derive"
    description = "add duration, wait time, hour, weekday and date"

    def apply(self, frame: pl.LazyFrame) -> pl.LazyFrame:
        pickup = pl.col(s.PICKUP_AT)
        return frame.with_columns(
            ((pl.col(s.DROPOFF_AT) - pickup).dt.total_seconds() / 60.0).alias(s.DURATION_MIN),
            ((pickup - pl.col(s.REQUEST_AT)).dt.total_seconds() / 60.0).alias(s.WAIT_MIN),
            pickup.dt.hour().cast(pl.Int8).alias(s.HOUR),
            # polars weekday is 1 (Monday) .. 7 (Sunday); 0-based indexes WEEKDAY_NAMES.
            (pickup.dt.weekday() - 1).cast(pl.Int8).alias(s.WEEKDAY),
            pickup.dt.date().alias(s.DATE),
        )


class WithinPeriod(FilterStep):
    """Drops trips whose pickup falls outside the file's month.

    Every TLC file carries a handful of stray records from other months.
    """

    name = "within_period"

    def __init__(self, start: datetime, end: datetime) -> None:
        self._start = start
        self._end = end
        self.description = f"pickup in [{start:%Y-%m-%d}, {end:%Y-%m-%d})"

    def _predicate(self) -> pl.Expr:
        return pl.col(s.PICKUP_AT).is_between(self._start, self._end, closed="left")


class RangeFilter(FilterStep):
    """Keeps rows whose `column` lies in ``(low, high]`` and is not null."""

    def __init__(self, name: str, column: str, low: float, high: float, unit: str) -> None:
        self.name = name
        self._column = column
        self._low = low
        self._high = high
        self.description = f"{low:g} < {column} <= {high:g} {unit}"

    def _predicate(self) -> pl.Expr:
        value = pl.col(self._column)
        return value.is_not_null() & (value > self._low) & (value <= self._high)


class PlausibleSpeed(FilterStep):
    """Drops GPS/meter glitches: an average speed no car reaches in the city."""

    name = "plausible_speed"

    def __init__(self, max_mph: float) -> None:
        self._max_mph = max_mph
        self.description = f"average speed <= {max_mph:g} mph"

    def _predicate(self) -> pl.Expr:
        mph = pl.col(s.DISTANCE_MI) / (pl.col(s.DURATION_MIN) / 60.0)
        return mph <= self._max_mph


@dataclass(frozen=True)
class StepReport:
    name: str
    description: str
    rows_before: int
    rows_after: int

    @property
    def removed(self) -> int:
        return self.rows_before - self.rows_after


@dataclass(frozen=True)
class CleanResult:
    frame: pl.DataFrame
    steps: tuple[StepReport, ...]

    @property
    def rows_in(self) -> int:
        return self.steps[0].rows_before if self.steps else self.frame.height

    @property
    def rows_out(self) -> int:
        return self.frame.height


class CleaningPipeline:
    """Pipeline: runs the steps in order and accounts for every dropped row."""

    def __init__(self, steps: Sequence[CleaningStep]) -> None:
        self._steps = tuple(steps)

    def apply(self, frame: pl.LazyFrame) -> pl.LazyFrame:
        """Chain the steps lazily, without per-step accounting (for remote scans)."""
        for step in self._steps:
            frame = step.apply(frame)
        return frame

    def run(self, frame: pl.LazyFrame) -> CleanResult:
        current = frame.collect()
        reports = []
        for step in self._steps:
            before = current.height
            current = step.apply(current.lazy()).collect()
            reports.append(StepReport(step.name, step.description, before, current.height))
        return CleanResult(current, tuple(reports))


#: Bump when a rule in `default_pipeline` changes: cached aggregates embed it.
RULES_VERSION = 1


class Sample(CleaningStep):
    """Keeps a reproducible random fraction of the trips (quick runs)."""

    name = "sample"

    def __init__(self, fraction: float, seed: int = 7) -> None:
        if not 0 < fraction <= 1:
            raise ValueError("sample fraction must be in (0, 1]")
        self._fraction = fraction
        self._seed = seed
        self.description = f"random {fraction:.0%} of the cleaned trips (absolute counts shrink)"

    def apply(self, frame: pl.LazyFrame) -> pl.LazyFrame:
        # Sampling needs the materialised frame; the pipeline collects per step anyway.
        return frame.collect().sample(fraction=self._fraction, seed=self._seed).lazy()


def default_pipeline(
    start: datetime, end: datetime, sample_fraction: float | None = None
) -> CleaningPipeline:
    return CleaningPipeline(
        [
            DeriveColumns(),
            WithinPeriod(start, end),
            RangeFilter("duration", s.DURATION_MIN, 1.0, 240.0, "min"),
            RangeFilter("distance", s.DISTANCE_MI, 0.0, 100.0, "mi"),
            RangeFilter("fare", s.FARE, 0.0, 500.0, "USD"),
            PlausibleSpeed(80.0),
            *([Sample(sample_fraction)] if sample_fraction is not None else []),
        ]
    )
