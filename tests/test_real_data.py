"""Sanity checks on a real TLC month (downloads ~75 MB; run with ``-m network``).

These guard the source adapters against schema changes in new TLC releases
and catch analyses that run but produce implausible numbers.
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from uber_trips.app import StudyOptions, run_study
from uber_trips.months import Month
from uber_trips.paths import DATA_DIR_ENV, DataPaths

pytestmark = pytest.mark.network

REAL_MONTH = Month.parse(os.environ.get("UBER_TRIPS_TEST_MONTH", "2026-10"))


def test_yellow_month_is_plausible(tmp_path: Path) -> None:
    paths = DataPaths(Path(os.environ.get(DATA_DIR_ENV, str(tmp_path / "data"))))
    state = run_study(StudyOptions(source="yellow"), REAL_MONTH, paths, tmp_path / "report")
    assert state.report is not None
    results = {r.key: r for r in state.report.results}

    assert state.report.rows_out > 1_000_000
    assert state.report.rows_out / state.report.rows_in > 0.85
    fares = results["fare_summary"].headline
    assert 8 < float(fares["fare_mean"]) < 60
    assert 2 < float(fares["fare_per_mile"]) < 15
    assert float(results["fare_model"].headline["r_squared"]) > 0.6
    assert 1.0 <= float(results["passengers"].headline["passengers_per_trip"]) < 2.5
    assert results["zone_activity"].table["pickups"].sum() == state.report.rows_out
