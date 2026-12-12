from __future__ import annotations

import json
from pathlib import Path

import polars as pl

from uber_trips.analyses.base import AnalysisResult
from uber_trips.cleaning import StepReport
from uber_trips.report import (
    HtmlDashboardWriter,
    JsonSummaryWriter,
    MarkdownWriter,
    Report,
    format_value,
    table_rows,
)


def sample_report(chart: Path | None = None) -> Report:
    answered = AnalysisResult(
        key="fare_summary",
        title="Fare <summary>",
        question="What does a trip cost?",
        table=pl.DataFrame({"fare_mean": [29.43], "trips": [16_263_885]}),
        headline={"trips": 16_263_885, "fare_mean": 29.433},
        note="Base fare only.",
    )
    missing = AnalysisResult(
        key="cancellations",
        title="Cancellations",
        question="How many trips are cancelled?",
        note="Completed trips only.",
        available=False,
    )
    return Report(
        source_label="Uber (NYC)",
        period="2026-10",
        rows_in=16_273_187,
        rows_out=16_263_885,
        cleaning=(StepReport("fare", "0 < fare <= 500 USD", 10, 7),),
        results=(answered, missing),
        charts={"fare_summary": chart} if chart else {},
    )


def test_format_value() -> None:
    assert format_value(16263885) == "16,263,885"
    assert format_value(29.433) == "29.4"
    assert format_value(12345.6) == "12,346"
    assert format_value(float("nan")) == "n/a"
    assert format_value("Mon 08:00") == "Mon 08:00"
    assert format_value(None) == "None"


def test_json_summary(tmp_path: Path) -> None:
    path = JsonSummaryWriter().write(sample_report(), tmp_path)
    payload = json.loads(path.read_text())
    assert payload["cleaning"] == [{"step": "fare", "rule": "0 < fare <= 500 USD", "removed": 3}]
    assert payload["results"]["cancellations"] == {
        "available": False,
        "headline": {},
        "note": "Completed trips only.",
    }


def test_markdown_lists_answers_then_limits(tmp_path: Path) -> None:
    chart = tmp_path / "charts" / "fare_summary.png"
    chart.parent.mkdir()
    chart.write_bytes(b"png")
    text = MarkdownWriter().write(sample_report(chart), tmp_path).read_text()
    assert text.index("## Fare <summary>") < text.index("## Not answerable from this source")
    assert "![Fare <summary>](charts/fare_summary.png)" in text
    assert "| fare_mean | trips |" in text
    assert "- **Cancellations** - Completed trips only." in text


def test_dashboard_is_self_contained_and_escaped(tmp_path: Path) -> None:
    chart = tmp_path / "c.png"
    chart.write_bytes(b"\x89PNG")
    html = HtmlDashboardWriter().write(sample_report(chart), tmp_path).read_text(encoding="utf-8")
    assert "Fare &lt;summary&gt;" in html
    assert "data:image/png;base64,iVBORw==" in html
    assert '<div class="label">Trips analysed</div><div class="value">16,263,885</div>' in html
    assert '<div class="label">Median wait</div>' not in html  # no such headline
    assert html.rstrip().endswith("</html>")


def test_long_tables_say_they_are_truncated() -> None:
    columns, rows = table_rows(pl.DataFrame({"n": list(range(250))}))
    assert columns == ["n"]
    assert len(rows) == 201
    assert rows[-1] == ["... first 200 of 250 rows"]
