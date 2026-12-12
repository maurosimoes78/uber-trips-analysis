from __future__ import annotations

from datetime import datetime
from typing import Any

import pytest

from uber_trips import schema as s
from uber_trips.analyses.base import AnalysisContext
from uber_trips.analyses.demand import DailyTrips, Passengers, TripsByHour, WeekdayHour

from .conftest import TripFactory, make_trip

MON = datetime(2026, 10, 5)
TUE = datetime(2026, 10, 6)
MON2 = datetime(2026, 10, 12)


def at(day: datetime, hour: int, **kw: Any) -> dict[str, Any]:
    return make_trip(pickup=day.replace(hour=hour), **kw)


def test_trips_by_hour_averages_over_days(trips: TripFactory, context: AnalysisContext) -> None:
    frame = trips([at(MON, 8), at(MON, 8), at(MON, 8), at(TUE, 8), at(TUE, 3)])
    result = TripsByHour().run(frame, context)
    by_hour = {r[s.HOUR]: r for r in result.table.iter_rows(named=True)}
    assert by_hour[8]["trips"] == 4
    assert by_hour[8]["trips_per_day"] == 2.0
    assert by_hour[3]["share"] == pytest.approx(0.2)
    assert result.headline["peak_hour"] == 8
    assert by_hour[0]["trips"] == 0  # hours without trips are kept as zero
    assert result.headline["quietest_hour"] == 0


def test_weekday_hour_divides_by_days_of_that_weekday(
    trips: TripFactory, context: AnalysisContext
) -> None:
    # Two Mondays: 3 trips at 08h in total -> 1.5 per Monday.
    frame = trips([at(MON, 8), at(MON, 8), at(MON2, 8), at(TUE, 9)])
    result = WeekdayHour().run(frame, context)
    monday_8 = result.table.filter((result.table[s.WEEKDAY] == 0) & (result.table[s.HOUR] == 8))
    assert monday_8["avg_trips"].item() == 1.5
    assert result.headline["busiest_slot"] == "Mon 08:00"
    assert result.headline["busiest_weekday"] == "Mon"
    assert result.headline["quietest_weekday"] == "Tue"


def test_daily_trips(trips: TripFactory, context: AnalysisContext) -> None:
    frame = trips([at(MON, 8, fare=10.0), at(MON, 9, fare=5.0), at(TUE, 8, fare=7.0)])
    result = DailyTrips().run(frame, context)
    assert result.table["trips"].to_list() == [2, 1]
    assert result.table["fare_revenue"].to_list() == [15.0, 7.0]
    assert result.headline["busiest_day"] == "2026-10-05"
    assert result.headline["mean_daily_trips"] == 1.5


def test_passengers_ignores_unknown_counts(trips: TripFactory, context: AnalysisContext) -> None:
    frame = trips(
        [
            at(MON, 8, passengers=1),
            at(MON, 8, passengers=3),
            at(MON, 9, passengers=0),
            at(MON, 9, passengers=None),
        ]
    )
    result = Passengers().run(frame, context)
    assert result.headline["passengers_total"] == 4
    assert result.headline["passengers_per_trip"] == 2.0
    assert result.headline["solo_share"] == 0.5
    assert result.headline["trips_with_count"] == 0.5


def test_passengers_unavailable_without_capability(
    trips: TripFactory, context: AnalysisContext
) -> None:
    ride_hailing = AnalysisContext("Uber", frozenset({s.REQUEST_AT}), zones=context.zones)
    result = Passengers().run(trips([at(MON, 8)]), ride_hailing)
    assert not result.available
    assert result.note == "Uber does not record: passengers."
    assert result.table.is_empty()


def test_hours_without_trips_count_as_zero(trips: TripFactory, context: AnalysisContext) -> None:
    frame = trips([at(MON, 8), at(MON, 9), at(MON, 9)])
    result = TripsByHour().run(frame, context)
    assert result.table.height == 24
    assert result.headline["quietest_hour"] == 0
    assert result.headline["quietest_trips_per_day"] == 0.0
    grid = WeekdayHour().run(frame, context).table
    assert grid.height == 24  # one weekday present x 24 hours
    assert grid["trips"].sum() == 3


def test_daily_trips_fill_days_without_trips(trips: TripFactory, context: AnalysisContext) -> None:
    frame = trips([at(MON, 8), at(datetime(2026, 10, 7), 8)])  # nothing on Tuesday the 6th
    result = DailyTrips().run(frame, context)
    assert result.table["trips"].to_list() == [1, 0, 1]
    assert result.table["day"].to_list() == ["Mon", "Tue", "Wed"]
    assert result.headline["quietest_day"] == "2026-10-06"


def test_passengers_by_hour_covers_the_whole_day(
    trips: TripFactory, context: AnalysisContext
) -> None:
    result = Passengers().run(trips([at(MON, 8, passengers=2)]), context)
    assert result.table.height == 24
    assert result.table["passengers"].sum() == 2
