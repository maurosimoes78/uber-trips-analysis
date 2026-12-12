from __future__ import annotations

from datetime import date, datetime

import polars as pl
import pytest

from uber_trips import schema as s
from uber_trips.cleaning import (
    CleaningPipeline,
    PlausibleSpeed,
    RangeFilter,
    Sample,
    WithinPeriod,
    default_pipeline,
)
from uber_trips.sources import conform

from .conftest import MONTH, TripFactory, make_trip


def test_derive_columns(trips: TripFactory) -> None:
    # 2026-10-04 is a Sunday.
    row = trips([make_trip(pickup=datetime(2026, 10, 4, 23, 30), minutes=12.5)]).row(0, named=True)
    assert row[s.DURATION_MIN] == 12.5
    assert row[s.WAIT_MIN] == 4.0
    assert row[s.HOUR] == 23
    assert row[s.WEEKDAY] == 6
    assert row[s.DATE] == date(2026, 10, 4)


def test_within_period_is_half_open(trips: TripFactory) -> None:
    frame = trips(
        [
            make_trip(pickup=datetime(2026, 9, 30, 23, 59)),
            make_trip(pickup=datetime(2026, 10, 1)),
            make_trip(pickup=datetime(2026, 11, 1)),
        ]
    )
    kept = WithinPeriod(MONTH.start, MONTH.end).apply(frame.lazy()).collect()
    assert kept[s.PICKUP_AT].to_list() == [datetime(2026, 10, 1)]


def test_range_filter_excludes_low_bound_nulls_and_above_high(trips: TripFactory) -> None:
    frame = trips(
        [make_trip(fare=0.0), make_trip(fare=0.01), make_trip(fare=500.0), make_trip(fare=500.5)]
    ).with_columns(
        pl.when(pl.col(s.FARE) == 0.01).then(None).otherwise(pl.col(s.FARE)).alias(s.FARE)
    )
    step = RangeFilter("fare", s.FARE, 0.0, 500.0, "USD")
    assert step.apply(frame.lazy()).collect()[s.FARE].to_list() == [500.0]
    assert step.description == "0 < fare <= 500 USD"


def test_plausible_speed(trips: TripFactory) -> None:
    frame = trips([make_trip(miles=10.0, minutes=10.0), make_trip(miles=10.0, minutes=5.0)])
    # 60 mph is kept, 120 mph is dropped.
    assert PlausibleSpeed(80.0).apply(frame.lazy()).collect().height == 1


def test_pipeline_accounts_for_each_removed_row() -> None:
    raw = conform(
        pl.DataFrame(
            [
                make_trip(),
                make_trip(minutes=0.5),  # too short
                make_trip(miles=0.0),  # no distance
                make_trip(fare=-3.0),  # refund
                make_trip(pickup=datetime(2026, 9, 1)),  # other month
            ]
        ).lazy()
    )
    result = default_pipeline(MONTH.start, MONTH.end).run(raw)
    removed = {step.name: step.removed for step in result.steps}
    assert removed == {
        "derive": 0,
        "within_period": 1,
        "duration": 1,
        "distance": 1,
        "fare": 1,
        "plausible_speed": 0,
    }
    assert (result.rows_in, result.rows_out) == (5, 1)


def test_lazy_apply_matches_accounted_run(trips: TripFactory) -> None:
    frame = trips([make_trip(), make_trip(fare=-1.0)])
    pipeline = CleaningPipeline([RangeFilter("fare", s.FARE, 0.0, 500.0, "USD")])
    assert pipeline.apply(frame.lazy()).collect().equals(pipeline.run(frame.lazy()).frame)


def test_empty_pipeline_reports_frame_size(trips: TripFactory) -> None:
    result = CleaningPipeline([]).run(trips([make_trip()]).lazy())
    assert (result.rows_in, result.rows_out) == (1, 1)


def test_sample_step_is_reproducible_and_validated(trips: TripFactory) -> None:
    frame = trips([make_trip(fare=float(f)) for f in range(1, 101)])
    first = Sample(0.3).apply(frame.lazy()).collect()
    assert first.height == 30
    assert first.equals(Sample(0.3).apply(frame.lazy()).collect())
    with pytest.raises(ValueError):
        Sample(0.0)


def test_default_pipeline_appends_sampling_only_when_asked() -> None:
    names = [s.name for s in default_pipeline(MONTH.start, MONTH.end, 0.5)._steps]
    assert names[-1] == "sample"
    assert "sample" not in [s.name for s in default_pipeline(MONTH.start, MONTH.end)._steps]
