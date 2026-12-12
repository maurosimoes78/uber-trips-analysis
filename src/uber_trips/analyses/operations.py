"""Ride-hailing operations: rider wait times and driver earnings.

TLC trip records are de-identified, so drivers and riders cannot be ranked
individually. Earnings by pickup zone and by company are the
closest answer the data supports to "best and worst drivers".
"""

from __future__ import annotations

import polars as pl

from uber_trips import schema as s
from uber_trips.analyses.base import Analysis, AnalysisContext, Headline, ZoneAnalysis, number
from uber_trips.zones import BOROUGH, UNMAPPED_BOROUGHS, ZONE, ZONE_ID

_MAX_WAIT_MIN = 60.0
REQUEST_HOUR = "request_hour"


def is_dispatch_wait() -> pl.Expr:
    """True for on-demand rides; pre-scheduled rides show waits of hours."""
    return pl.col(s.WAIT_MIN).is_between(0.0, _MAX_WAIT_MIN)


def dispatch_waits(frame: pl.DataFrame) -> pl.DataFrame:
    return frame.filter(is_dispatch_wait())


def earnings_aggregates() -> list[pl.Expr]:
    """Driver-side metrics shared by the zone and the company breakdowns."""
    pay, fare = pl.col(s.DRIVER_PAY), pl.col(s.FARE)
    return [
        pl.len().alias("trips"),
        (pay.sum() / (pl.col(s.DURATION_MIN).sum() / 60.0)).alias("pay_per_trip_hour"),
        (pay.sum() / pl.col(s.DISTANCE_MI).sum()).alias("pay_per_mile"),
        (pay.sum() / fare.sum()).alias("driver_share_of_fare"),
        (pl.col(s.TIP).sum() / fare.sum()).alias("tip_rate"),
    ]


class WaitTime(Analysis):
    key = "wait_time"
    title = "Rider wait time (request to pickup)"
    question = "How long do riders wait for a car, and when is it worst?"
    requires = frozenset({s.REQUEST_AT})

    def _precondition(self, frame: pl.DataFrame, context: AnalysisContext) -> str:
        if dispatch_waits(frame).is_empty():
            return f"no trip with a wait between 0 and {_MAX_WAIT_MIN:g} minutes."
        return ""

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        wait = dispatch_waits(frame).with_columns(
            pl.col(s.REQUEST_AT).dt.hour().cast(pl.Int8).alias(REQUEST_HOUR)
        )
        table = (
            wait.group_by(REQUEST_HOUR)
            .agg(
                pl.col(s.WAIT_MIN).median().alias("wait_median_min"),
                pl.col(s.WAIT_MIN).quantile(0.90).alias("wait_p90_min"),
                pl.len().alias("trips"),
            )
            .sort(REQUEST_HOUR)
        )
        worst = table.sort("wait_median_min", descending=True).row(0, named=True)
        return table, {
            "wait_median_min": round(number(wait[s.WAIT_MIN].median()), 2),
            "wait_p90_min": round(float(wait[s.WAIT_MIN].quantile(0.90) or 0.0), 2),
            "worst_hour": int(worst[REQUEST_HOUR]),
            "worst_hour_median_min": round(float(worst["wait_median_min"]), 2),
            "excluded_share": round(1 - wait.height / max(frame.height, 1), 4),
        }

    def _note(self, context: AnalysisContext) -> str:
        return f"Waits outside 0-{_MAX_WAIT_MIN:g} min (scheduled rides) or missing are excluded."


class ZoneEarnings(ZoneAnalysis):
    key = "zone_earnings"
    title = "Driver earnings by pickup zone"
    question = "Where do drivers earn the most and the least per hour on trip?"
    requires = frozenset({s.DRIVER_PAY})

    def __init__(self, min_trips: int = 5000, limit: int = 10) -> None:
        self._min_trips = min_trips
        self._limit = limit

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        ranked = (
            frame.group_by(s.PU_ZONE)
            .agg(earnings_aggregates())
            .filter(pl.col("trips") >= self._min_trips)
            .join(self.zones(context), left_on=s.PU_ZONE, right_on=ZONE_ID, how="left")
            .filter(pl.col(BOROUGH).is_in(UNMAPPED_BOROUGHS).not_())
            .sort("pay_per_trip_hour", descending=True)
        )
        overall = frame.select(earnings_aggregates()).row(0, named=True)
        headline: Headline = {
            "pay_per_trip_hour": round(float(overall["pay_per_trip_hour"]), 2),
            "driver_share_of_fare": round(float(overall["driver_share_of_fare"]), 3),
            "zones_ranked": ranked.height,
        }
        if ranked.is_empty():
            return ranked, headline
        # Disjoint halves: with few qualifying zones none is labelled both ways.
        best_count = min(self._limit, (ranked.height + 1) // 2)
        worst_count = min(self._limit, ranked.height - best_count)
        table = pl.concat(
            [
                ranked.head(best_count).with_columns(rank=pl.lit("best")),
                ranked.tail(worst_count).with_columns(rank=pl.lit("worst")),
            ]
        )
        best, worst = ranked.row(0, named=True), ranked.row(-1, named=True)
        headline |= {
            "best_zone": f"{best[ZONE]} ({best[BOROUGH]})",
            "best_zone_pay_per_hour": round(float(best["pay_per_trip_hour"]), 2),
            "worst_zone": f"{worst[ZONE]} ({worst[BOROUGH]})",
            "worst_zone_pay_per_hour": round(float(worst["pay_per_trip_hour"]), 2),
        }
        return table, headline

    def _note(self, context: AnalysisContext) -> str:
        return (
            f"Zones with at least {self._min_trips:,} pickups. Pay per hour counts time "
            "with a rider on board only, so it overstates hourly income."
        )


class ProviderComparison(Analysis):
    key = "provider_comparison"
    title = "Company comparison"
    question = "How do the ride-hailing companies compare on price, wait and driver pay?"
    requires = frozenset({s.DRIVER_PAY, s.REQUEST_AT})

    def _precondition(self, frame: pl.DataFrame, context: AnalysisContext) -> str:
        if frame[s.PROVIDER].n_unique() < 2:
            return "only one company in this source (use --source fhvhv to compare)."
        return ""

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        table = (
            frame.group_by(s.PROVIDER)
            .agg(
                *earnings_aggregates(),
                pl.col(s.FARE).mean().alias("fare_mean"),
                (pl.col(s.FARE).sum() / pl.col(s.DISTANCE_MI).sum()).alias("fare_per_mile"),
                pl.col(s.WAIT_MIN).filter(is_dispatch_wait()).median().alias("wait_median_min"),
            )
            .with_columns((pl.col("trips") / pl.col("trips").sum()).alias("market_share"))
            .sort("trips", descending=True)
        )
        top = table.row(0, named=True)
        return table, {
            "companies": table.height,
            "leader": str(top[s.PROVIDER]),
            "leader_share": round(float(top["market_share"]), 3),
        }
