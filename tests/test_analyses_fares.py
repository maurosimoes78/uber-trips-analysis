from __future__ import annotations

import numpy as np
import pytest

from uber_trips import schema as s
from uber_trips.analyses.base import AnalysisContext
from uber_trips.analyses.fares import BinnedFare, FareDistribution, FareModel, FareSummary

from .conftest import TripFactory, make_trip


def test_fare_summary(trips: TripFactory, context: AnalysisContext) -> None:
    frame = trips(
        [
            make_trip(fare=10.0, tip=2.0, total=14.0, miles=2.0, minutes=10.0),
            make_trip(fare=30.0, tip=0.0, total=33.0, miles=6.0, minutes=30.0),
        ]
    )
    result = FareSummary().run(frame, context)
    h = result.headline
    assert h["trips"] == 2
    assert h["fare_mean"] == 20.0
    assert h["total_mean"] == 23.5
    assert h["tipped_share"] == 0.5
    assert h["tip_rate"] == pytest.approx(0.05)
    assert h["fare_per_mile"] == 5.0
    assert h["fare_per_minute"] == 1.0
    assert result.note == "test fares"


def test_fare_distribution_bins_and_caps(trips: TripFactory, context: AnalysisContext) -> None:
    frame = trips([make_trip(fare=f) for f in (1.0, 3.0, 3.5, 250.0)])
    result = FareDistribution(bin_width=2.0, upper=10.0).run(frame, context)
    bins = dict(zip(result.table["bin_start"], result.table["trips"], strict=True))
    assert bins == {0.0: 1, 2.0: 2, 8.0: 1}  # 250 lands in the last bin
    assert result.headline["modal_bin"] == "$2-4"
    assert result.headline["share_above_upper"] == 0.25


def test_binned_fare_quartiles_and_drops_out_of_range(
    trips: TripFactory, context: AnalysisContext
) -> None:
    frame = trips(
        [make_trip(miles=m, fare=f) for m, f in ((0.5, 5.0), (0.8, 7.0), (1.5, 9.0), (40.0, 99.0))]
    )
    analysis = BinnedFare("by_distance", "By distance", s.DISTANCE_MI, (0, 1, 2), "distance")
    result = analysis.run(frame, context)
    assert result.table["lo"].to_list() == [0.0, 1.0]
    assert result.table["trips"].to_list() == [2, 1]
    assert result.table["fare_median"].to_list() == [6.0, 9.0]
    assert analysis.question == "How does the fare grow with trip distance?"
    assert -1.0 <= float(result.headline["pearson_r"]) <= 1.0


def test_fare_model_recovers_exact_tariff(trips: TripFactory, context: AnalysisContext) -> None:
    rng = np.random.default_rng(3)
    rows = []
    for miles, minutes in zip(rng.uniform(1, 10, 50), rng.uniform(5, 40, 50), strict=True):
        fare = 2.5 + 1.75 * miles + 0.5 * minutes
        rows.append(make_trip(miles=float(miles), minutes=float(minutes), fare=float(fare)))
    result = FareModel().run(trips(rows), context)
    assert result.headline["base_usd"] == pytest.approx(2.5, abs=0.01)
    assert result.headline["per_mile_usd"] == pytest.approx(1.75, abs=0.001)
    assert result.headline["per_minute_usd"] == pytest.approx(0.5, abs=0.001)
    assert result.headline["r_squared"] == pytest.approx(1.0)
    assert result.table["term"].to_list() == ["base", "per_mile", "per_minute"]


def test_binned_fare_reports_trips_beyond_the_last_edge(
    trips: TripFactory, context: AnalysisContext
) -> None:
    frame = trips([make_trip(miles=m) for m in (0.5, 1.5, 1.7, 40.0)])
    analysis = BinnedFare("by_distance", "By distance", s.DISTANCE_MI, (0, 1, 2), "distance")
    assert analysis.run(frame, context).headline["share_outside_bins"] == 0.25


def test_fare_model_survives_degenerate_input(trips: TripFactory, context: AnalysisContext) -> None:
    result = FareModel().run(trips([make_trip()]), context)
    assert result.available
    assert result.headline["r_squared"] == 0.0
    constant = trips(
        [make_trip(fare=10.1, miles=m, minutes=t) for m, t in ((1, 5), (3, 9), (7, 4))]
    )
    headline = FareModel().run(constant, context).headline
    assert headline["r_squared"] == 0.0
    assert str(headline["per_mile_usd"]) == "0.0"
