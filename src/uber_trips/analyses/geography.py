"""Where trips start and end: borough flows, top routes and zone activity."""

from __future__ import annotations

import polars as pl

from uber_trips import schema as s
from uber_trips.analyses.base import AnalysisContext, Headline, ZoneAnalysis
from uber_trips.zones import BOROUGH, UNMAPPED_BOROUGHS, ZONE, ZONE_ID


def with_zone_names(frame: pl.DataFrame, zones: pl.DataFrame) -> pl.DataFrame:
    """Attach pickup/drop-off borough and zone names to `frame`."""

    def renamed(prefix: str) -> pl.DataFrame:
        return zones.rename(
            {ZONE_ID: f"{prefix}_zone_id", BOROUGH: f"{prefix}_borough", ZONE: f"{prefix}_zone"}
        )

    return frame.join(renamed("pu"), on=s.PU_ZONE, how="left").join(
        renamed("do"), on=s.DO_ZONE, how="left"
    )


class BoroughFlows(ZoneAnalysis):
    key = "borough_flows"
    title = "Origin-destination share by borough"
    question = "Between which boroughs do people travel?"

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        named = with_zone_names(frame.select(s.PU_ZONE, s.DO_ZONE), self.zones(context))
        table = (
            named.group_by(s.PU_BOROUGH, s.DO_BOROUGH)
            .agg(pl.len().alias("trips"))
            .with_columns((pl.col("trips") / pl.col("trips").sum()).alias("share"))
            .sort("trips", descending=True)
        )
        # Shares stay relative to all trips; rankings skip the non-places.
        mapped = (
            pl.col(s.PU_BOROUGH).is_in(UNMAPPED_BOROUGHS).not_()
            & pl.col(s.DO_BOROUGH).is_in(UNMAPPED_BOROUGHS).not_()
        )
        known = table.filter(mapped)
        same = known.filter(pl.col(s.PU_BOROUGH) == pl.col(s.DO_BOROUGH))["share"].sum()
        headline: Headline = {
            "intra_borough_share": round(float(same), 3),
            "outside_or_unknown_share": round(float(table.filter(~mapped)["share"].sum()), 3),
        }
        if not known.is_empty():
            top = known.row(0, named=True)
            headline["top_flow"] = f"{top[s.PU_BOROUGH]} -> {top[s.DO_BOROUGH]}"
            headline["top_flow_share"] = round(float(top["share"]), 3)
        return table, headline


class TopRoutes(ZoneAnalysis):
    key = "top_routes"
    title = "Most frequent zone-to-zone routes"
    question = "Which origin-destination pairs are the most common?"

    def __init__(self, limit: int = 15) -> None:
        self._limit = limit

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        routes = (
            frame.group_by(s.PU_ZONE, s.DO_ZONE)
            .agg(
                pl.len().alias("trips"),
                pl.col(s.FARE).median().alias("fare_median"),
                pl.col(s.DURATION_MIN).median().alias("duration_median_min"),
                pl.col(s.DISTANCE_MI).median().alias("distance_median_mi"),
            )
            .sort("trips", descending=True)
            .head(self._limit)
        )
        table = with_zone_names(routes, self.zones(context)).select(
            "pu_zone",
            "pu_borough",
            "do_zone",
            "do_borough",
            "trips",
            "fare_median",
            "duration_median_min",
            "distance_median_mi",
        )
        top = table.row(0, named=True)
        return table, {
            "top_route": f"{top['pu_zone']} -> {top['do_zone']}",
            "top_route_trips": int(top["trips"]),
        }


class ZoneActivity(ZoneAnalysis):
    key = "zone_activity"
    title = "Pickups and drop-offs by taxi zone"
    question = "Which zones generate and attract the most trips?"

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        pickups = frame.group_by(s.PU_ZONE).agg(pl.len().alias("pickups"))
        dropoffs = frame.group_by(s.DO_ZONE).agg(pl.len().alias("dropoffs"))
        table = (
            self.zones(context)
            .join(pickups, left_on=ZONE_ID, right_on=s.PU_ZONE, how="left")
            .join(dropoffs, left_on=ZONE_ID, right_on=s.DO_ZONE, how="left")
            .with_columns(pl.col("pickups", "dropoffs").fill_null(0))
            .with_columns(
                (pl.col("dropoffs").cast(pl.Int64) - pl.col("pickups")).alias("net_inflow"),
            )
            .sort("pickups", descending=True)
        )
        unmapped = pl.col(BOROUGH).is_in(UNMAPPED_BOROUGHS)
        places = table.filter(~unmapped)
        top_pu = places.row(0, named=True)
        top_do = places.sort("dropoffs", descending=True).row(0, named=True)
        return table, {
            "top_pickup_zone": f"{top_pu[ZONE]} ({top_pu[BOROUGH]})",
            "top_pickup_trips": int(top_pu["pickups"]),
            "top_dropoff_zone": f"{top_do[ZONE]} ({top_do[BOROUGH]})",
            "top_dropoff_trips": int(top_do["dropoffs"]),
            "dropoffs_outside_or_unknown_share": round(
                float(table.filter(unmapped)["dropoffs"].sum()) / max(frame.height, 1), 4
            ),
        }
