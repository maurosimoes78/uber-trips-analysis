"""When people ride: trips (and passengers, where recorded) by hour and day."""

from __future__ import annotations

import polars as pl

from uber_trips import schema as s
from uber_trips.analyses.base import Analysis, AnalysisContext, Headline, number


def days_per_weekday(frame: pl.DataFrame) -> pl.DataFrame:
    """How many calendar days of each weekday the frame covers."""
    return frame.select(s.DATE, s.WEEKDAY).unique().group_by(s.WEEKDAY).agg(pl.len().alias("days"))


def hour_grid() -> pl.DataFrame:
    """All 24 hours, so an hour without trips shows as zero instead of vanishing."""
    return pl.DataFrame({s.HOUR: list(range(24))}, schema={s.HOUR: pl.Int8})


def weekday_label() -> pl.Expr:
    """Weekday index (0 = Monday) as a readable name for tables."""
    return (
        pl.col(s.WEEKDAY)
        .replace_strict(dict(enumerate(s.WEEKDAY_NAMES)), return_dtype=pl.String)
        .alias("day")
    )


class TripsByHour(Analysis):
    key = "trips_by_hour"
    title = "Trips by hour of day"
    question = "At what time of day are there more trips?"

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        days = max(frame[s.DATE].n_unique(), 1)
        counts = frame.group_by(s.HOUR).agg(pl.len().alias("trips"))
        table = (
            hour_grid()
            .join(counts, on=s.HOUR, how="left")
            .with_columns(pl.col("trips").fill_null(0))
            .with_columns(
                (pl.col("trips") / days).alias("trips_per_day"),
                (pl.col("trips") / pl.col("trips").sum()).alias("share"),
            )
        )
        peak = table.sort("trips", descending=True).row(0, named=True)
        low = table.sort("trips").row(0, named=True)
        return table, {
            "peak_hour": int(peak[s.HOUR]),
            "peak_trips_per_day": round(float(peak["trips_per_day"]), 1),
            "quietest_hour": int(low[s.HOUR]),
            "quietest_trips_per_day": round(float(low["trips_per_day"]), 1),
        }


class WeekdayHour(Analysis):
    key = "weekday_hour"
    title = "Average trips by weekday and hour"
    question = "Which weekday/hour slots are the busiest?"

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        counts = frame.group_by(s.WEEKDAY, s.HOUR).agg(pl.len().alias("trips"))
        table = (
            days_per_weekday(frame)
            .join(hour_grid(), how="cross")
            .join(counts, on=[s.WEEKDAY, s.HOUR], how="left")
            .with_columns(pl.col("trips").fill_null(0))
            .with_columns((pl.col("trips") / pl.col("days")).alias("avg_trips"), weekday_label())
            .sort(s.WEEKDAY, s.HOUR)
        )
        top = table.sort("avg_trips", descending=True).row(0, named=True)
        by_day = (
            table.group_by(s.WEEKDAY)
            .agg(pl.col("avg_trips").sum().alias("avg_daily_trips"))
            .sort("avg_daily_trips", descending=True)
        )
        return table, {
            "busiest_slot": f"{s.WEEKDAY_NAMES[top[s.WEEKDAY]]} {top[s.HOUR]:02d}:00",
            "busiest_slot_avg_trips": round(float(top["avg_trips"]), 1),
            "busiest_weekday": s.WEEKDAY_NAMES[int(by_day[s.WEEKDAY][0])],
            "quietest_weekday": s.WEEKDAY_NAMES[int(by_day[s.WEEKDAY][-1])],
        }


class DailyTrips(Analysis):
    key = "daily_trips"
    title = "Trips per day"
    question = "How does demand move across the days of the month?"

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        counts = frame.group_by(s.DATE).agg(
            pl.len().alias("trips"), pl.col(s.FARE).sum().alias("fare_revenue")
        )
        # Every calendar day between the first and last trip, so a day without
        # trips shows as zero instead of vanishing.
        calendar = frame.select(
            pl.date_range(pl.col(s.DATE).min(), pl.col(s.DATE).max()).alias(s.DATE)
        )
        table = (
            calendar.join(counts, on=s.DATE, how="left")
            .with_columns(
                pl.col("trips", "fare_revenue").fill_null(0),
                (pl.col(s.DATE).dt.weekday() - 1).cast(pl.Int8).alias(s.WEEKDAY),
            )
            .with_columns(weekday_label())
            .sort(s.DATE)
        )
        top = table.sort("trips", descending=True).row(0, named=True)
        low = table.sort("trips").row(0, named=True)
        return table, {
            "mean_daily_trips": round(number(table["trips"].mean()), 1),
            "busiest_day": str(top[s.DATE]),
            "busiest_day_trips": int(top["trips"]),
            "quietest_day": str(low[s.DATE]),
            "quietest_day_trips": int(low["trips"]),
        }


class Passengers(Analysis):
    key = "passengers"
    title = "Passengers per trip"
    question = "How many passengers ride, and how many per trip?"
    requires = frozenset({s.PASSENGERS})

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        # Zero and null counts are meter-entry gaps, not empty cabs.
        known = frame.filter(pl.col(s.PASSENGERS) > 0)
        days = max(frame[s.DATE].n_unique(), 1)
        by_hour = known.group_by(s.HOUR).agg(
            pl.col(s.PASSENGERS).sum().alias("passengers"),
            pl.col(s.PASSENGERS).mean().alias("passengers_per_trip"),
        )
        table = (
            hour_grid()
            .join(by_hour, on=s.HOUR, how="left")
            .with_columns(pl.col("passengers").fill_null(0))
            .with_columns((pl.col("passengers") / days).alias("passengers_per_day"))
        )
        peak = table.sort("passengers", descending=True).row(0, named=True)
        return table, {
            "passengers_total": int(known[s.PASSENGERS].sum()),
            "passengers_per_trip": round(number(known[s.PASSENGERS].mean()), 2),
            "solo_share": round(number((known[s.PASSENGERS] == 1).mean()), 3),
            "peak_passenger_hour": int(peak[s.HOUR]),
            "trips_with_count": round(known.height / max(frame.height, 1), 3),
        }
