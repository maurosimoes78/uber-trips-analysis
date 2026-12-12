"""Static charts for the analysis results.

Each chart type is a **Strategy** (`ChartRenderer`); `ChartRenderer.render`
is a **Template Method** that owns the figure, the title block and the
house style, while subclasses only draw the marks. Which renderer draws
which analysis is decided once, in `default_renderers` (the composition
root passes it to the report).
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path
from typing import ClassVar

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import polars as pl
from matplotlib.axes import Axes
from matplotlib.collections import PolyCollection
from matplotlib.colors import LinearSegmentedColormap, LogNorm
from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter

from uber_trips import schema as s
from uber_trips.analyses.base import AnalysisResult, number
from uber_trips.analyses.operations import REQUEST_HOUR
from uber_trips.zones import ZONE, ZONE_ID, ZoneShape

# Palette: one categorical order (never cycled), one sequential ramp.
SURFACE = "#fcfcfb"
INK = "#0b0b0b"
INK_SECONDARY = "#52514e"
GRID = "#e4e3df"
SERIES = ("#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#4a3aa7")
SEQUENTIAL = LinearSegmentedColormap.from_list(
    "blues",
    ["#cde2fb", "#9ec5f4", "#6da7ec", "#3987e5", "#256abf", "#184f95", "#0d366b"],
)
NO_DATA = "#efeeea"

plt.rcParams.update(
    {
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
        "axes.edgecolor": GRID,
        "axes.labelcolor": INK_SECONDARY,
        "axes.titlecolor": INK,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "xtick.color": INK_SECONDARY,
        "ytick.color": INK_SECONDARY,
        "font.size": 10,
        "legend.frameon": False,
        "savefig.facecolor": SURFACE,
    }
)


def thousands(value: float, _pos: object = None) -> str:
    if abs(value) >= 1e6:
        return f"{value / 1e6:.1f}M"
    if abs(value) >= 1e3:
        return f"{value / 1e3:.0f}k"
    return f"{value:.0f}"


def hour_ticks(ax: Axes) -> None:
    ax.set_xticks(range(0, 24, 2), [f"{h:02d}h" for h in range(0, 24, 2)])


class ChartRenderer(ABC):
    """Template Method: figure + title block + style; subclasses draw marks."""

    size: tuple[float, float] = (9.0, 4.6)

    def render(self, result: AnalysisResult, source_label: str) -> Figure:
        figure = plt.figure(figsize=self.size)
        self._draw(figure, result.table)
        figure.suptitle(result.title, x=0.01, y=0.98, ha="left", fontsize=13, color=INK)
        figure.text(0.01, 0.915, result.question, ha="left", fontsize=9.5, color=INK_SECONDARY)
        figure.text(
            0.99,
            0.01,
            f"Source: NYC TLC trip records - {source_label}",
            ha="right",
            fontsize=7.5,
            color=INK_SECONDARY,
        )
        figure.tight_layout(rect=(0, 0.03, 1, 0.9))
        return figure

    def _axes(self, figure: Figure) -> Axes:
        return figure.add_subplot(1, 1, 1)

    @abstractmethod
    def _draw(self, figure: Figure, table: pl.DataFrame) -> None: ...


class HourBars(ChartRenderer):
    """Bars over the 24 hours of the day for one column of the table."""

    def __init__(self, column: str, label: str) -> None:
        self._column = column
        self._label = label

    def _draw(self, figure: Figure, table: pl.DataFrame) -> None:
        ax = self._axes(figure)
        ax.bar(table[s.HOUR], table[self._column], color=SERIES[0], width=0.8)
        hour_ticks(ax)
        ax.set_xlabel("Hour of pickup")
        ax.set_ylabel(self._label)
        ax.yaxis.set_major_formatter(thousands)
        ax.grid(axis="x", visible=False)
        peak = table.sort(self._column, descending=True).row(0, named=True)
        ax.annotate(
            thousands(peak[self._column]),
            (peak[s.HOUR], peak[self._column]),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            color=INK,
            fontsize=9,
        )


class WeekdayHourHeatmap(ChartRenderer):
    size = (10.0, 4.4)

    def _draw(self, figure: Figure, table: pl.DataFrame) -> None:
        ax = self._axes(figure)
        grid = np.full((7, 24), np.nan)
        for row in table.iter_rows(named=True):
            grid[row[s.WEEKDAY], row[s.HOUR]] = row["avg_trips"]
        image = ax.imshow(grid, aspect="auto", cmap=SEQUENTIAL)
        ax.set_yticks(range(7), s.WEEKDAY_NAMES)
        hour_ticks(ax)
        ax.grid(False)
        bar = figure.colorbar(image, ax=ax, fraction=0.03, pad=0.01)
        bar.set_label("Average trips per hour")
        bar.formatter = FuncFormatter(thousands)
        bar.update_ticks()


class DailyLine(ChartRenderer):
    def _draw(self, figure: Figure, table: pl.DataFrame) -> None:
        ax = self._axes(figure)
        dates = table[s.DATE].to_list()
        ax.plot(dates, table["trips"], color=SERIES[0], linewidth=2)
        weekend = table.filter(pl.col(s.WEEKDAY) >= 5)
        ax.scatter(
            weekend[s.DATE].to_list(),
            weekend["trips"],
            s=36,
            color=SERIES[0],
            edgecolor=SURFACE,
            linewidth=2,
            zorder=3,
            label="Saturday / Sunday",
        )
        ax.set_ylabel("Trips per day")
        ax.yaxis.set_major_formatter(thousands)
        ax.set_ylim(bottom=0)
        ax.legend(loc="lower right")
        figure.autofmt_xdate()


class FareHistogram(ChartRenderer):
    def _draw(self, figure: Figure, table: pl.DataFrame) -> None:
        ax = self._axes(figure)
        starts = table["bin_start"].to_numpy()
        width = float(np.diff(starts).min()) if len(starts) > 1 else 1.0
        ax.bar(starts, table["share"] * 100, width=width * 0.9, align="edge", color=SERIES[0])
        ax.set_xlabel("Fare (USD); the last bin collects everything above it")
        ax.set_ylabel("Share of trips (%)")
        ax.grid(axis="x", visible=False)


class QuantileBand(ChartRenderer):
    """Median fare per bin with the interquartile range as a band."""

    def __init__(self, x_label: str) -> None:
        self._x_label = x_label

    def _draw(self, figure: Figure, table: pl.DataFrame) -> None:
        ax = self._axes(figure)
        x = table["measure_median"]
        ax.fill_between(
            x,
            table["fare_p25"],
            table["fare_p75"],
            color=SERIES[0],
            alpha=0.18,
            linewidth=0,
            label="25th-75th percentile",
        )
        ax.plot(
            x,
            table["fare_median"],
            color=SERIES[0],
            linewidth=2,
            marker="o",
            markersize=5,
            label="Median fare",
        )
        ax.set_xlabel(self._x_label)
        ax.set_ylabel("Fare (USD)")
        ax.set_ylim(bottom=0)
        ax.legend(loc="upper left")


class WaitLines(ChartRenderer):
    def _draw(self, figure: Figure, table: pl.DataFrame) -> None:
        ax = self._axes(figure)
        for color, column, label in (
            (SERIES[0], "wait_median_min", "Median"),
            (SERIES[1], "wait_p90_min", "90th percentile"),
        ):
            ax.plot(table[REQUEST_HOUR], table[column], color=color, linewidth=2, label=label)
            ax.annotate(
                label,
                (table[REQUEST_HOUR][-1], table[column][-1]),
                xytext=(4, 0),
                textcoords="offset points",
                va="center",
                color=INK_SECONDARY,
                fontsize=8.5,
            )
        hour_ticks(ax)
        ax.set_xlabel("Hour of request")
        ax.set_ylabel("Minutes from request to pickup")
        ax.set_ylim(bottom=0)
        ax.legend(loc="upper left")


class BoroughMatrix(ChartRenderer):
    size = (8.0, 6.0)
    _ORDER = ("Manhattan", "Brooklyn", "Queens", "Bronx", "Staten Island", "EWR", "N/A", "Unknown")
    _LABELS: ClassVar[dict[str, str]] = {"Staten Island": "Staten Is.", "N/A": "Outside NYC"}

    def _draw(self, figure: Figure, table: pl.DataFrame) -> None:
        ax = self._axes(figure)
        present = set(table[s.PU_BOROUGH].drop_nulls()) | set(table[s.DO_BOROUGH].drop_nulls())
        names = [b for b in self._ORDER if b in present] + sorted(present - set(self._ORDER))
        index = {name: i for i, name in enumerate(names)}
        grid = np.zeros((len(names), len(names)))
        for row in table.drop_nulls([s.PU_BOROUGH, s.DO_BOROUGH]).iter_rows(named=True):
            grid[index[row[s.PU_BOROUGH]], index[row[s.DO_BOROUGH]]] += row["share"] * 100
        peak = float(max(grid.ravel().tolist(), default=0.0))
        image = ax.imshow(grid, cmap=SEQUENTIAL, norm=LogNorm(vmin=0.01, vmax=peak))
        for (i, j), value in np.ndenumerate(grid):
            if value >= 0.05:
                ink = SURFACE if value > peak / 8 else INK
                ax.text(j, i, f"{value:.1f}", ha="center", va="center", fontsize=8, color=ink)
        labels = [self._LABELS.get(str(n), str(n)) for n in names]
        ax.set_xticks(range(len(names)), labels, rotation=30, ha="right")
        ax.set_yticks(range(len(names)), labels)
        ax.set_xlabel("Drop-off borough")
        ax.set_ylabel("Pickup borough")
        ax.grid(False)
        figure.colorbar(image, ax=ax, fraction=0.04, pad=0.02).set_label("Share of trips (%)")


class ZoneChoropleth(ChartRenderer):
    """Pickups and drop-offs per taxi zone, side by side on one colour scale."""

    size = (12.0, 6.4)

    def __init__(self, shapes: Sequence[ZoneShape]) -> None:
        self._shapes = list(shapes)

    def _draw(self, figure: Figure, table: pl.DataFrame) -> None:
        # Scale on mapped zones only: "Outside of NYC" has no polygon but huge counts.
        mapped = table.filter(pl.col(ZONE_ID).is_in([shape.zone_id for shape in self._shapes]))
        values = {r[ZONE_ID]: r for r in mapped.iter_rows(named=True)}
        top = max(number(mapped["pickups"].max()), number(mapped["dropoffs"].max()), 1.0)
        norm = LogNorm(vmin=max(top / 1e4, 1.0), vmax=top)
        grid = figure.add_gridspec(1, 3, width_ratios=(1, 1, 0.035))
        for position, (column, title) in enumerate(
            (("pickups", "Pickups"), ("dropoffs", "Drop-offs"))
        ):
            ax = figure.add_subplot(grid[0, position])
            polygons, colors = [], []
            for shape in self._shapes:
                count = values.get(shape.zone_id, {}).get(column, 0)
                color = SEQUENTIAL(norm(count)) if count > 0 else NO_DATA
                for ring in shape.rings:
                    polygons.append(ring)
                    colors.append(color)
            ax.add_collection(
                PolyCollection(polygons, facecolors=colors, edgecolors=SURFACE, linewidths=0.3)
            )
            ax.autoscale_view()
            ax.set_aspect("equal")
            ax.set_axis_off()
            ax.set_title(title, loc="left", color=INK_SECONDARY, fontsize=10)
        image = plt.cm.ScalarMappable(norm=norm, cmap=SEQUENTIAL)
        bar = figure.colorbar(image, cax=figure.add_subplot(grid[0, 2]))
        bar.set_label("Trips (log scale)")


class RankedBars(ChartRenderer):
    """Horizontal bars, largest on top; optional colour by a group column."""

    size = (10.0, 6.0)

    def __init__(
        self, value: str, label_columns: Sequence[str], x_label: str, group: str | None = None
    ) -> None:
        self._value = value
        self._label_columns = list(label_columns)
        self._x_label = x_label
        self._group = group

    def _label(self, row: dict[str, object]) -> str:
        return " -> ".join(str(row[c]) for c in self._label_columns)

    def _draw(self, figure: Figure, table: pl.DataFrame) -> None:
        ax = self._axes(figure)
        ordered = table.sort(self._value)
        rows = list(ordered.iter_rows(named=True))
        groups = sorted({r[self._group] for r in rows}, key=str) if self._group else [None]
        colors = {g: SERIES[i] for i, g in enumerate(groups)}
        for g in groups:
            ys = [i for i, r in enumerate(rows) if self._group is None or r[self._group] == g]
            ax.barh(
                ys,
                [rows[i][self._value] for i in ys],
                color=colors[g],
                height=0.7,
                label=None if g is None else str(g),
            )
        ax.set_yticks(range(len(rows)), [self._label(r) for r in rows], fontsize=8.5)
        ax.set_xlabel(self._x_label)
        ax.xaxis.set_major_formatter(thousands)
        ax.grid(axis="y", visible=False)
        if self._group:
            ax.legend(loc="lower right")


class SmallMultiples(ChartRenderer):
    """One bar panel per metric, so metrics of different scale never share an axis."""

    size = (12.0, 4.2)

    def __init__(self, category: str, metrics: Sequence[tuple[str, str]]) -> None:
        self._category = category
        self._metrics = list(metrics)

    def _draw(self, figure: Figure, table: pl.DataFrame) -> None:
        names = sorted(table[self._category].to_list())
        colors = [SERIES[i] for i in range(len(names))]
        ordered = table.sort(self._category)
        for position, (column, label) in enumerate(self._metrics, start=1):
            ax = figure.add_subplot(1, len(self._metrics), position)
            values = ordered[column].to_list()
            ax.bar(names, values, color=colors, width=0.6)
            for x, v in enumerate(values):
                ax.annotate(
                    f"{v:,.2f}",
                    (x, v),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha="center",
                    fontsize=8.5,
                    color=INK,
                )
            ax.set_title(label, loc="left", fontsize=9.5, color=INK_SECONDARY)
            ax.grid(axis="x", visible=False)
            ax.margins(y=0.15)


class MonthlyPanels(ChartRenderer):
    """Demand and average fare per month as two stacked panels (no dual axis)."""

    size = (10.0, 6.0)

    def _draw(self, figure: Figure, table: pl.DataFrame) -> None:
        months = table["month"].to_list()
        top = figure.add_subplot(2, 1, 1)
        top.plot(
            months, table["trips_per_day"], color=SERIES[0], linewidth=2, marker="o", markersize=5
        )
        top.set_ylabel("Trips per day")
        top.yaxis.set_major_formatter(thousands)
        top.tick_params(labelbottom=False)
        bottom = figure.add_subplot(2, 1, 2, sharex=top)
        bottom.plot(
            months, table["fare_mean"], color=SERIES[0], linewidth=2, marker="o", markersize=5
        )
        bottom.set_ylabel("Mean fare (USD)")
        bottom.tick_params(axis="x", rotation=45)


def default_renderers(shapes: Sequence[ZoneShape] | None) -> dict[str, ChartRenderer]:
    """Which renderer draws which analysis (keys of `default_analyses`)."""
    renderers: dict[str, ChartRenderer] = {
        "trips_by_hour": HourBars("trips_per_day", "Average trips per day"),
        "weekday_hour": WeekdayHourHeatmap(),
        "daily_trips": DailyLine(),
        "passengers": HourBars("passengers_per_day", "Average passengers per day"),
        "fare_distribution": FareHistogram(),
        "fare_by_distance": QuantileBand("Trip distance (miles, bin median)"),
        "fare_by_duration": QuantileBand("Trip duration (minutes, bin median)"),
        "wait_time": WaitLines(),
        "borough_flows": BoroughMatrix(),
        "top_routes": RankedBars("trips", ["pu_zone", "do_zone"], "Trips in the month"),
        "zone_earnings": RankedBars(
            "pay_per_trip_hour", [ZONE], "Driver pay per hour with a rider (USD)", group="rank"
        ),
        "provider_comparison": SmallMultiples(
            s.PROVIDER,
            [
                ("market_share", "Market share"),
                ("fare_per_mile", "Fare per mile (USD)"),
                ("wait_median_min", "Median wait (min)"),
                ("pay_per_trip_hour", "Driver pay per trip-hour (USD)"),
            ],
        ),
        "monthly_trend": MonthlyPanels(),
    }
    if shapes:
        renderers["zone_activity"] = ZoneChoropleth(shapes)
    return renderers


def save(figure: Figure, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(path, dpi=130)
    plt.close(figure)
    return path
