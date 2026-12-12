from __future__ import annotations

from datetime import datetime, timedelta

import polars as pl
import pytest

from uber_trips import schema as s
from uber_trips.analyses.base import AnalysisContext
from uber_trips.analyses.geography import BoroughFlows, TopRoutes, ZoneActivity
from uber_trips.analyses.operations import ProviderComparison, WaitTime, ZoneEarnings

from .conftest import TripFactory, make_trip

# Synthetic zones: 1-2 Manhattan, 3-4 Brooklyn, 5-6 Queens.


def test_borough_flows(trips: TripFactory, context: AnalysisContext) -> None:
    frame = trips(
        [make_trip(pu_zone_id=1, do_zone_id=2)] * 3 + [make_trip(pu_zone_id=1, do_zone_id=5)]
    )
    result = BoroughFlows().run(frame, context)
    assert result.headline == {
        "top_flow": "Manhattan -> Manhattan",
        "top_flow_share": 0.75,
        "intra_borough_share": 0.75,
        "outside_or_unknown_share": 0.0,
    }


def test_zone_analyses_need_the_lookup(trips: TripFactory) -> None:
    bare = AnalysisContext("Test", frozenset())
    result = BoroughFlows().run(trips([make_trip()]), bare)
    assert not result.available
    assert "zone lookup" in result.note


def test_top_routes_names_zones_and_limits(trips: TripFactory, context: AnalysisContext) -> None:
    frame = trips(
        [make_trip(pu_zone_id=5, do_zone_id=1, fare=50.0)] * 2
        + [make_trip(pu_zone_id=3, do_zone_id=4)]
    )
    result = TopRoutes(limit=1).run(frame, context)
    assert result.table.height == 1
    row = result.table.row(0, named=True)
    assert (row["pu_zone"], row["do_zone"], row["trips"]) == ("JFK Airport", "Midtown", 2)
    assert row["fare_median"] == 50.0


def test_zone_activity_counts_and_fills_missing_zones(
    trips: TripFactory, context: AnalysisContext
) -> None:
    frame = trips([make_trip(pu_zone_id=1, do_zone_id=2), make_trip(pu_zone_id=1, do_zone_id=1)])
    table = ZoneActivity().run(frame, context).table
    counts = {
        r["zone_id"]: (r["pickups"], r["dropoffs"], r["net_inflow"])
        for r in table.iter_rows(named=True)
    }
    assert counts[1] == (2, 1, -1)
    assert counts[2] == (0, 1, 1)
    assert counts[6] == (0, 0, 0)


def test_wait_time_excludes_scheduled_rides(trips: TripFactory, context: AnalysisContext) -> None:
    pickup = datetime(2026, 10, 5, 8)
    scheduled = make_trip(pickup=pickup, request_at=pickup - timedelta(hours=3))
    frame = trips([make_trip(pickup=pickup)] * 3 + [scheduled])  # make_trip waits 4 min
    result = WaitTime().run(frame, context)
    assert result.headline["wait_median_min"] == 4.0
    assert result.headline["excluded_share"] == 0.25
    assert "60" in result.note


def test_zone_earnings_ranks_best_and_worst(trips: TripFactory, context: AnalysisContext) -> None:
    frame = trips(
        [make_trip(pu_zone_id=1, driver_pay=30.0, minutes=30.0)] * 2  # $60/h
        + [make_trip(pu_zone_id=3, driver_pay=10.0, minutes=30.0)] * 2  # $20/h
        + [make_trip(pu_zone_id=5, driver_pay=90.0, minutes=30.0)]  # below min_trips
    )
    result = ZoneEarnings(min_trips=2, limit=1).run(frame, context)
    assert result.table["rank"].to_list() == ["best", "worst"]
    assert result.headline["best_zone"] == "Midtown (Manhattan)"
    assert result.headline["best_zone_pay_per_hour"] == 60.0
    assert result.headline["worst_zone_pay_per_hour"] == 20.0
    assert result.headline["zones_ranked"] == 2


def test_zone_earnings_without_busy_zones_keeps_overall_figures(
    trips: TripFactory, context: AnalysisContext
) -> None:
    result = ZoneEarnings(min_trips=10).run(trips([make_trip(minutes=30.0)]), context)
    assert result.table.is_empty()
    assert result.headline == {
        "pay_per_trip_hour": 15.0,
        "driver_share_of_fare": 0.75,
        "zones_ranked": 0,
    }


def test_provider_comparison(trips: TripFactory, context: AnalysisContext) -> None:
    frame = trips(
        [make_trip(provider="Uber", fare=20.0)] * 3 + [make_trip(provider="Lyft", fare=10.0)]
    )
    result = ProviderComparison().run(frame, context)
    assert result.headline == {"companies": 2, "leader": "Uber", "leader_share": 0.75}
    lyft = result.table.filter(pl.col(s.PROVIDER) == "Lyft").row(0, named=True)
    assert lyft["fare_per_mile"] == 5.0
    assert lyft["driver_share_of_fare"] == pytest.approx(0.75)


def test_provider_comparison_needs_two_companies(
    trips: TripFactory, context: AnalysisContext
) -> None:
    result = ProviderComparison().run(trips([make_trip()]), context)
    assert not result.available
    assert "--source fhvhv" in result.note


def test_rankings_skip_unknown_and_outside_nyc(
    trips: TripFactory, context: AnalysisContext
) -> None:
    # Zone 7 is "Outside of NYC" (borough N/A), like TLC zone 265.
    frame = trips(
        [make_trip(pu_zone_id=7, do_zone_id=7)] * 3
        + [make_trip(pu_zone_id=1, do_zone_id=7)] * 3
        + [make_trip(pu_zone_id=1, do_zone_id=2)] * 2
    )
    flows = BoroughFlows().run(frame, context).headline
    assert flows["top_flow"] == "Manhattan -> Manhattan"
    assert flows["intra_borough_share"] == 0.25
    assert flows["outside_or_unknown_share"] == 0.75
    activity = ZoneActivity().run(frame, context).headline
    assert activity["top_dropoff_zone"] == "Downtown (Manhattan)"
    assert activity["dropoffs_outside_or_unknown_share"] == 0.75


def test_zone_earnings_halves_are_disjoint_with_few_zones(
    trips: TripFactory, context: AnalysisContext
) -> None:
    frame = trips(
        [
            make_trip(pu_zone_id=z, driver_pay=pay, minutes=60.0)
            for z, pay in ((1, 30.0), (3, 20.0), (5, 10.0))
        ]
    )
    table = ZoneEarnings(min_trips=1, limit=10).run(frame, context).table
    assert table.select("pu_zone_id", "rank").rows() == [(1, "best"), (3, "best"), (5, "worst")]


def test_wait_time_unavailable_when_every_ride_is_scheduled(
    trips: TripFactory, context: AnalysisContext
) -> None:
    pickup = datetime(2026, 10, 5, 8)
    frame = trips([make_trip(pickup=pickup, request_at=pickup - timedelta(hours=2))])
    result = WaitTime().run(frame, context)
    assert not result.available
    assert "between 0 and 60" in result.note


def test_wait_time_groups_by_request_hour(trips: TripFactory, context: AnalysisContext) -> None:
    # Requested at 07:58, picked up at 08:02.
    pickup = datetime(2026, 10, 5, 8, 2)
    frame = trips([make_trip(pickup=pickup)])
    result = WaitTime().run(frame, context)
    assert result.table["request_hour"].to_list() == [7]
    assert result.headline["worst_hour"] == 7


def test_zone_earnings_skip_outside_nyc(trips: TripFactory, context: AnalysisContext) -> None:
    frame = trips(
        [
            make_trip(pu_zone_id=7, driver_pay=99.0, minutes=30.0),
            make_trip(pu_zone_id=1, driver_pay=10.0, minutes=30.0),
        ]
    )
    result = ZoneEarnings(min_trips=1).run(frame, context)
    assert result.headline["zones_ranked"] == 1
    assert result.headline["best_zone"] == "Midtown (Manhattan)"
