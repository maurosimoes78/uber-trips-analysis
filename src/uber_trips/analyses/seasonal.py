"""Seasonality across months (the month-level frame comes from `seasonality`)."""

from __future__ import annotations

import polars as pl

from uber_trips.analyses.base import Analysis, AnalysisContext, Headline, number
from uber_trips.seasonality import MONTH


class MonthlyTrend(Analysis):
    key = "monthly_trend"
    title = "Monthly seasonality"
    question = "How do demand and fares change across the year?"
    needs_trips = False

    def _precondition(self, frame: pl.DataFrame, context: AnalysisContext) -> str:
        if context.monthly is None or context.monthly.height < 2:
            return "monthly aggregates not collected (run with --season-months >= 2)."
        return ""

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        assert context.monthly is not None  # guaranteed by _precondition
        mean = context.monthly["trips_per_day"].mean()
        table = context.monthly.sort(MONTH).with_columns(
            (pl.col("trips_per_day") / mean).alias("demand_index")
        )
        peak = table.sort("trips_per_day", descending=True).row(0, named=True)
        low = table.sort("trips_per_day").row(0, named=True)
        cheap = table.sort("fare_mean").row(0, named=True)
        dear = table.sort("fare_mean", descending=True).row(0, named=True)
        return table, {
            "months": table.height,
            "peak_month": str(peak[MONTH]),
            "peak_demand_index": round(float(peak["demand_index"]), 3),
            "low_month": str(low[MONTH]),
            "low_demand_index": round(float(low["demand_index"]), 3),
            "fare_mean_low_month": str(cheap[MONTH]),
            "fare_mean_low": round(number(cheap["fare_mean"]), 2),
            "fare_mean_high_month": str(dear[MONTH]),
            "fare_mean_high": round(number(dear["fare_mean"]), 2),
        }
