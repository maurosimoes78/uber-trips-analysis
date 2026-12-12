"""The whole study on synthetic TLC-shaped files: CLI, pipeline, charts, reports."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from uber_trips.analyses import default_analyses
from uber_trips.app import StudyOptions, build_study, run_study
from uber_trips.charts import default_renderers
from uber_trips.cli import main
from uber_trips.paths import DataPaths
from uber_trips.pipeline import ReferenceStage, StudyState
from uber_trips.zones import load_lookup, load_shapes

from .conftest import MONTH


@pytest.mark.parametrize(
    ("source", "expected_unavailable"),
    [
        ("uber", {"passengers", "provider_comparison"}),
        ("fhvhv", {"passengers"}),
        ("yellow", {"wait_time", "zone_earnings", "provider_comparison"}),
    ],
)
def test_study_per_source(
    synthetic_data: DataPaths, tmp_path: Path, source: str, expected_unavailable: set[str]
) -> None:
    options = StudyOptions(source=source, season_months=3, download=False)
    state = run_study(options, MONTH, synthetic_data, tmp_path)
    assert state.report is not None
    unrecorded = {"cancellations", "driver_ranking", "rider_ranking"}
    assert {r.key for r in state.report.unavailable} == expected_unavailable | unrecorded

    renderable = set(default_renderers(load_shapes(synthetic_data.zone_shapes)))
    assert renderable <= {a.key for a in default_analyses()}, "renderer for an unknown analysis"
    assert "zone_activity" in renderable
    with_data = {r.key for r in state.report.available if not r.table.is_empty()}
    assert set(state.charts) == with_data & renderable
    assert all(path.stat().st_size > 10_000 for path in state.charts.values())

    summary = json.loads((tmp_path / "summary.json").read_text())
    assert summary["rows_out"] == state.report.rows_out > 0
    assert summary["results"]["monthly_trend"]["headline"]["months"] == 3
    dashboard = (tmp_path / "dashboard.html").read_text(encoding="utf-8")
    assert dashboard.count("data:image/png;base64,") == len(state.charts)
    assert "Not answerable from this source" in dashboard


def test_sample_fraction_keeps_cleaning_accounting(
    synthetic_data: DataPaths, tmp_path: Path
) -> None:
    source, pipeline = build_study(
        StudyOptions(sample_fraction=0.5, download=False), synthetic_data
    )
    state = pipeline.run(StudyState(source=source, month=MONTH, out_dir=tmp_path))
    assert state.clean is not None
    *_, cleaned, sampled = state.clean.steps
    assert sampled.name == "sample"
    assert state.clean.rows_out == sampled.rows_after
    assert sampled.rows_after == pytest.approx(cleaned.rows_after * 0.5, abs=1)


def test_stages_fail_loudly_out_of_order(synthetic_data: DataPaths, tmp_path: Path) -> None:
    source, pipeline = build_study(StudyOptions(download=False), synthetic_data)
    state = StudyState(source=source, month=MONTH, out_dir=tmp_path)
    clean = next(stage for stage in pipeline.stages if stage.name == "clean")
    with pytest.raises(RuntimeError, match="load stage"):
        clean(state)


def test_cli_run_offline(
    synthetic_data: DataPaths, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    out = tmp_path / "report"
    code = main(
        [
            "--data-dir",
            str(synthetic_data.root),
            "run",
            "--source",
            "yellow",
            "--month",
            str(MONTH),
            "--offline",
            "--out",
            str(out),
        ]
    )
    assert code == 0
    printed = capsys.readouterr().out
    assert printed.startswith("NYC yellow taxi 2026-10:")
    assert (out / "summary.md").exists()


def test_cli_rejects_unknown_source() -> None:
    with pytest.raises(SystemExit):
        main(["run", "--source", "bolt", "--month", "2026-10"])


def test_missing_zone_files_degrade_to_unavailable(
    synthetic_data: DataPaths, tmp_path: Path
) -> None:
    trips_only = DataPaths(tmp_path / "data")
    trips_only.raw.mkdir(parents=True)
    name = f"fhvhv_tripdata_{MONTH}.parquet"
    (trips_only.raw / name).write_bytes((synthetic_data.raw / name).read_bytes())
    state = run_study(StudyOptions(download=False), MONTH, trips_only, tmp_path / "out")
    assert state.report is not None
    by_key = {r.key: r for r in state.report.results}
    assert not by_key["borough_flows"].available
    assert "zone lookup" in by_key["borough_flows"].note
    assert "zone_activity" not in state.charts
    assert by_key["fare_summary"].available


def test_reference_stage_survives_a_failed_fetch(zone_paths: DataPaths, tmp_path: Path) -> None:
    def refuse() -> None:
        raise OSError("HTTP 403")

    stage = ReferenceStage(refuse, lambda: load_lookup(zone_paths.zone_lookup), lambda: None)
    source, _ = build_study(StudyOptions(download=False), zone_paths)
    state = StudyState(source=source, month=MONTH, out_dir=tmp_path)
    stage(state)
    assert state.zones is not None
    assert state.shapes is None
