from __future__ import annotations

from collections.abc import Callable, Sequence
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

import polars as pl
import pytest

from uber_trips import schema as s
from uber_trips.analyses.base import AnalysisContext
from uber_trips.cleaning import DeriveColumns
from uber_trips.months import Month
from uber_trips.paths import DataPaths
from uber_trips.sources import conform
from uber_trips.synthetic import write_dataset, write_zones
from uber_trips.zones import load_lookup

MONTH = Month(2026, 10)
ALL_CAPABILITIES = frozenset({s.REQUEST_AT, s.DRIVER_PAY, s.PASSENGERS})

TripFactory = Callable[[Sequence[dict[str, Any]]], pl.DataFrame]


def make_trip(
    pickup: datetime = datetime(2026, 10, 5, 8, 0),
    minutes: float = 10.0,
    miles: float = 2.0,
    fare: float = 10.0,
    **overrides: Any,
) -> dict[str, Any]:
    row: dict[str, Any] = {
        s.PICKUP_AT: pickup,
        s.DROPOFF_AT: pickup + timedelta(minutes=minutes),
        s.PU_ZONE: 1,
        s.DO_ZONE: 2,
        s.DISTANCE_MI: miles,
        s.FARE: fare,
        s.TIP: 0.0,
        s.TOTAL: fare,
        s.PROVIDER: "Uber",
        s.REQUEST_AT: pickup - timedelta(minutes=4),
        s.DRIVER_PAY: fare * 0.75,
        s.PASSENGERS: 1,
    }
    row.update(overrides)
    return row


@pytest.fixture
def trips() -> TripFactory:
    """Canonical trips with the derived columns, as the analyses receive them."""

    def build(rows: Sequence[dict[str, Any]]) -> pl.DataFrame:
        frame = conform(pl.DataFrame(list(rows)).lazy())
        return DeriveColumns().apply(frame).collect()

    return build


@pytest.fixture
def zone_paths(tmp_path: Path) -> DataPaths:
    paths = DataPaths(tmp_path / "data")
    write_zones(paths)
    return paths


@pytest.fixture
def zones(zone_paths: DataPaths) -> pl.DataFrame:
    return load_lookup(zone_paths.zone_lookup)


@pytest.fixture
def context(zones: pl.DataFrame) -> AnalysisContext:
    return AnalysisContext("Test source", ALL_CAPABILITIES, "test fares", zones)


@pytest.fixture(scope="session")
def synthetic_data(tmp_path_factory: pytest.TempPathFactory) -> DataPaths:
    """Three months of synthetic TLC-shaped files, shared by the slower tests."""
    root = tmp_path_factory.mktemp("synthetic")
    return write_dataset(root, MONTH.trailing(3), rows=6_000)
