"""Business questions as interchangeable analysis strategies."""

from __future__ import annotations

from uber_trips import schema as s
from uber_trips.analyses.base import Analysis, AnalysisContext, AnalysisResult
from uber_trips.analyses.demand import DailyTrips, Passengers, TripsByHour, WeekdayHour
from uber_trips.analyses.fares import BinnedFare, FareDistribution, FareModel, FareSummary
from uber_trips.analyses.geography import BoroughFlows, TopRoutes, ZoneActivity
from uber_trips.analyses.operations import ProviderComparison, WaitTime, ZoneEarnings
from uber_trips.analyses.seasonal import MonthlyTrend
from uber_trips.analyses.unsupported import unrecorded_questions

DISTANCE_EDGES = (0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30)
DURATION_EDGES = (0, 5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 90)


def default_analyses() -> list[Analysis]:
    """Factory for the standard report, in reading order."""
    return [
        TripsByHour(),
        WeekdayHour(),
        DailyTrips(),
        Passengers(),
        FareSummary(),
        FareDistribution(),
        BinnedFare(
            "fare_by_distance",
            "Fare by trip distance",
            s.DISTANCE_MI,
            DISTANCE_EDGES,
            "distance (mi)",
        ),
        BinnedFare(
            "fare_by_duration",
            "Fare by trip duration",
            s.DURATION_MIN,
            DURATION_EDGES,
            "duration (min)",
        ),
        FareModel(),
        WaitTime(),
        BoroughFlows(),
        ZoneActivity(),
        TopRoutes(),
        ZoneEarnings(),
        ProviderComparison(),
        MonthlyTrend(),
        *unrecorded_questions(),
    ]


__all__ = ["Analysis", "AnalysisContext", "AnalysisResult", "default_analyses"]
