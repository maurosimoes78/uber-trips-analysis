"""The notebook must run top to bottom (here on synthetic data, offline)."""

from __future__ import annotations

from pathlib import Path

import pytest

from uber_trips.paths import DATA_DIR_ENV, DataPaths

from .conftest import MONTH

NOTEBOOK = Path(__file__).parent.parent / "notebooks" / "uber_trips_analysis.ipynb"

nbformat = pytest.importorskip("nbformat")
nbclient = pytest.importorskip("nbclient")


def test_notebook_executes(
    synthetic_data: DataPaths, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    out = tmp_path / "report"
    monkeypatch.setenv(DATA_DIR_ENV, str(synthetic_data.root))
    monkeypatch.setenv("UBER_TRIPS_SOURCE", "fhvhv")
    monkeypatch.setenv("UBER_TRIPS_MONTH", str(MONTH))
    monkeypatch.setenv("UBER_TRIPS_SEASON_MONTHS", "3")
    monkeypatch.setenv("UBER_TRIPS_OFFLINE", "1")
    monkeypatch.setenv("UBER_TRIPS_OUT", str(out))
    notebook = nbformat.read(NOTEBOOK, as_version=4)
    nbclient.NotebookClient(
        notebook, timeout=300, resources={"metadata": {"path": str(NOTEBOOK.parent)}}
    ).execute()
    assert (out / "dashboard.html").exists()
    assert (out / "charts" / "provider_comparison.png").exists()
