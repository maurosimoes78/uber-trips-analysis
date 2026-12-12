"""What a trip costs, and how the price follows distance and duration."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import polars as pl

from uber_trips import schema as s
from uber_trips.analyses.base import Analysis, AnalysisContext, Headline, number


class FareSummary(Analysis):
    key = "fare_summary"
    title = "Fare summary"
    question = "What is the average cost of a trip?"

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        fare = pl.col(s.FARE)
        stats = frame.select(
            pl.len().alias("trips"),
            fare.mean().alias("fare_mean"),
            fare.median().alias("fare_median"),
            fare.quantile(0.10).alias("fare_p10"),
            fare.quantile(0.90).alias("fare_p90"),
            pl.col(s.TOTAL).mean().alias("total_mean"),
            pl.col(s.TIP).mean().alias("tip_mean"),
            (pl.col(s.TIP) > 0).mean().alias("tipped_share"),
            (pl.col(s.TIP).sum() / fare.sum()).alias("tip_rate"),
            (fare.sum() / pl.col(s.DISTANCE_MI).sum()).alias("fare_per_mile"),
            (fare.sum() / pl.col(s.DURATION_MIN).sum()).alias("fare_per_minute"),
            pl.col(s.DISTANCE_MI).mean().alias("distance_mean_mi"),
            pl.col(s.DURATION_MIN).mean().alias("duration_mean_min"),
        )
        row = stats.row(0, named=True)
        headline: Headline = {
            k: (int(v) if k == "trips" else round(float(v), 3)) for k, v in row.items()
        }
        return stats, headline

    def _note(self, context: AnalysisContext) -> str:
        return context.fare_definition


class FareDistribution(Analysis):
    key = "fare_distribution"
    title = "Fare distribution"
    question = "How are fares distributed?"

    def __init__(self, bin_width: float = 2.0, upper: float = 120.0) -> None:
        self._bin_width = bin_width
        self._upper = upper

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        width = self._bin_width
        # Fares above the upper bound collapse into the last bin.
        capped = pl.col(s.FARE).clip(upper_bound=self._upper - width / 2)
        table = (
            frame.group_by(((capped / width).floor() * width).alias("bin_start"))
            .agg(pl.len().alias("trips"))
            .sort("bin_start")
            .with_columns((pl.col("trips") / pl.col("trips").sum()).alias("share"))
        )
        mode = table.sort("trips", descending=True).row(0, named=True)
        above = number((frame[s.FARE] >= self._upper).mean())
        return table, {
            "modal_bin": f"${mode['bin_start']:.0f}-{mode['bin_start'] + width:.0f}",
            "share_above_upper": round(above, 4),
            "upper_usd": self._upper,
        }


class BinnedFare(Analysis):
    """Fare quartiles per bin of one trip measure (distance or duration).

    One class, parameterised by column and edges, instead of a near-copy
    per measure.
    """

    def __init__(
        self, key: str, title: str, column: str, edges: Sequence[float], unit: str
    ) -> None:
        self.key = key
        self.title = title
        self.question = f"How does the fare grow with trip {unit}?"
        self._column = column
        self._edges = list(edges)

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        edges = pl.Series(self._edges, dtype=pl.Float64)
        index = edges.search_sorted(frame[self._column], side="right").cast(pl.Int64) - 1
        inside = (index >= 0) & (index < len(self._edges) - 1)
        binned = frame.select(s.FARE, self._column).with_columns(bin=index).filter(inside)
        bounds = pl.DataFrame(
            {
                "bin": list(range(len(self._edges) - 1)),
                "lo": self._edges[:-1],
                "hi": self._edges[1:],
            },
            schema={"bin": pl.Int64, "lo": pl.Float64, "hi": pl.Float64},
        )
        table = (
            binned.group_by("bin")
            .agg(
                pl.len().alias("trips"),
                pl.col(self._column).median().alias("measure_median"),
                pl.col(s.FARE).quantile(0.25).alias("fare_p25"),
                pl.col(s.FARE).median().alias("fare_median"),
                pl.col(s.FARE).quantile(0.75).alias("fare_p75"),
            )
            .join(bounds, on="bin")
            .sort("bin")
            .drop("bin")
        )
        pearson = frame.select(pl.corr(self._column, s.FARE)).item()
        return table, {
            "pearson_r": round(number(pearson), 3),
            # Bins are [lo, hi); trips beyond the last edge are left out of the chart.
            "share_outside_bins": round(1 - binned.height / frame.height, 4),
        }


class FareModel(Analysis):
    """Ordinary least squares: fare = base + per_mile * miles + per_minute * minutes.

    Fitted from aggregated sums (the normal equations), so it is exact on
    the full month without materialising a design matrix.
    """

    key = "fare_model"
    title = "Linear fare model"
    question = "How much does each extra mile and minute add to the fare?"

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:
        d, t, y = pl.col(s.DISTANCE_MI), pl.col(s.DURATION_MIN), pl.col(s.FARE)
        sums = frame.select(
            n=pl.len().cast(pl.Float64),
            d=d.sum(),
            t=t.sum(),
            dd=(d * d).sum(),
            tt=(t * t).sum(),
            dt=(d * t).sum(),
            y=y.sum(),
            dy=(d * y).sum(),
            ty=(t * y).sum(),
            yy=(y * y).sum(),
        ).row(0, named=True)
        xtx = np.array(
            [
                [sums["n"], sums["d"], sums["t"]],
                [sums["d"], sums["dd"], sums["dt"]],
                [sums["t"], sums["dt"], sums["tt"]],
            ]
        )
        xty = np.array([sums["y"], sums["dy"], sums["ty"]])
        # lstsq rather than solve: degenerate inputs (e.g. one trip) give the
        # minimum-norm solution instead of a LinAlgError.
        beta = np.linalg.lstsq(xtx, xty, rcond=None)[0]
        sse = sums["yy"] - 2 * beta @ xty + beta @ xtx @ beta
        sst = sums["yy"] - sums["y"] ** 2 / sums["n"]
        # Relative tolerance: with constant fares `sst` is rounding noise, not variance.
        varies = sst > 1e-9 * max(sums["yy"], 1.0)
        r2 = min(max(1.0 - sse / sst, 0.0), 1.0) if varies else 0.0
        table = pl.DataFrame(
            {"term": ["base", "per_mile", "per_minute"], "coefficient": beta.tolist()}
        )
        return table, {
            # "+ 0.0" turns a rounded -0.0 into 0.0.
            "base_usd": round(float(beta[0]), 2) + 0.0,
            "per_mile_usd": round(float(beta[1]), 3) + 0.0,
            "per_minute_usd": round(float(beta[2]), 3) + 0.0,
            "r_squared": round(float(r2), 3),
        }
