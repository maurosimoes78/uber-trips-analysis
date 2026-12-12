"""Report outputs: JSON summary, Markdown summary and a static HTML dashboard.

Every output format is a **Strategy** (`ReportWriter`). The two document
formats share one walk over the report — a **Template Method** in
`DocumentWriter` — and differ only in how a heading, a table or a note is
spelled.
"""

from __future__ import annotations

import base64
import html
import json
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path

import polars as pl

from uber_trips.analyses.base import AnalysisResult
from uber_trips.cleaning import StepReport

_MAX_TABLE_ROWS = 200


@dataclass(frozen=True)
class Report:
    source_label: str
    period: str
    rows_in: int
    rows_out: int
    cleaning: tuple[StepReport, ...]
    results: tuple[AnalysisResult, ...]
    charts: dict[str, Path] = field(default_factory=dict)

    @property
    def available(self) -> list[AnalysisResult]:
        return [r for r in self.results if r.available]

    @property
    def unavailable(self) -> list[AnalysisResult]:
        return [r for r in self.results if not r.available]

    def result(self, key: str) -> AnalysisResult | None:
        return next((r for r in self.results if r.key == key), None)


def format_value(value: object) -> str:
    if isinstance(value, bool) or value is None:
        return str(value)
    if isinstance(value, int):
        return f"{value:,}"
    if isinstance(value, float):
        if value != value:  # NaN
            return "n/a"
        return f"{value:,.0f}" if abs(value) >= 1000 else f"{value:,.3g}"
    return str(value)


def table_rows(table: pl.DataFrame) -> tuple[list[str], list[list[str]]]:
    head = table.head(_MAX_TABLE_ROWS)
    rows = [[format_value(v) for v in row] for row in head.iter_rows()]
    if table.height > _MAX_TABLE_ROWS:
        rows.append(
            [f"... first {_MAX_TABLE_ROWS} of {table.height} rows"] + [""] * (head.width - 1)
        )
    return head.columns, rows


class ReportWriter(ABC):
    file_name: str

    def write(self, report: Report, out_dir: Path) -> Path:
        out_dir.mkdir(parents=True, exist_ok=True)
        path = out_dir / self.file_name
        path.write_text(self.render(report, out_dir), encoding="utf-8")
        return path

    @abstractmethod
    def render(self, report: Report, out_dir: Path) -> str: ...


class JsonSummaryWriter(ReportWriter):
    """Machine-readable headlines, used by tests and to fill the README."""

    file_name = "summary.json"

    def render(self, report: Report, out_dir: Path) -> str:
        payload = {
            "source": report.source_label,
            "period": report.period,
            "rows_in": report.rows_in,
            "rows_out": report.rows_out,
            "cleaning": [
                {"step": c.name, "rule": c.description, "removed": c.removed}
                for c in report.cleaning
            ],
            "results": {
                r.key: {"available": r.available, "headline": r.headline, "note": r.note}
                for r in report.results
            },
        }
        return json.dumps(payload, indent=2, default=str) + "\n"


class DocumentWriter(ReportWriter):
    """Template Method: the section order is fixed; subclasses spell the parts."""

    def render(self, report: Report, out_dir: Path) -> str:
        parts = [self._header(report), self._cleaning(report)]
        for result in report.available:
            chart = report.charts.get(result.key)
            parts.append(self._section(result, chart, out_dir))
        if report.unavailable:
            parts.append(self._unavailable(report.unavailable))
        parts.append(self._footer(report))
        return "\n".join(parts)

    @abstractmethod
    def _header(self, report: Report) -> str: ...

    @abstractmethod
    def _cleaning(self, report: Report) -> str: ...

    @abstractmethod
    def _section(self, result: AnalysisResult, chart: Path | None, out_dir: Path) -> str: ...

    @abstractmethod
    def _unavailable(self, results: list[AnalysisResult]) -> str: ...

    def _footer(self, report: Report) -> str:
        return ""


class MarkdownWriter(DocumentWriter):
    file_name = "summary.md"

    def _header(self, report: Report) -> str:
        return (
            f"# {report.source_label} - {report.period}\n\n"
            f"{report.rows_out:,} trips analysed out of {report.rows_in:,} records.\n"
        )

    def _cleaning(self, report: Report) -> str:
        lines = ["## Cleaning\n", "| step | rule | rows removed |", "|---|---|---:|"]
        lines += [f"| {c.name} | {c.description} | {c.removed:,} |" for c in report.cleaning]
        return "\n".join(lines) + "\n"

    def _section(self, result: AnalysisResult, chart: Path | None, out_dir: Path) -> str:
        lines = [f"## {result.title}\n", f"*{result.question}*\n"]
        lines += [f"- **{k}**: {format_value(v)}" for k, v in result.headline.items()]
        if result.note:
            lines.append(f"\n> {result.note}")
        if chart is not None:
            lines.append(f"\n![{result.title}]({chart.relative_to(out_dir).as_posix()})")
        columns, rows = table_rows(result.table)
        if rows:
            lines += ["", "| " + " | ".join(columns) + " |", "|" + "---|" * len(columns)]
            lines += ["| " + " | ".join(row) + " |" for row in rows]
        return "\n".join(lines) + "\n"

    def _unavailable(self, results: list[AnalysisResult]) -> str:
        lines = ["## Not answerable from this source\n"]
        lines += [f"- **{r.title}** - {r.note}" for r in results]
        return "\n".join(lines) + "\n"


class HtmlDashboardWriter(DocumentWriter):
    """A single self-contained HTML file: KPI tiles, charts inlined, data tables."""

    file_name = "dashboard.html"

    #: (analysis key, headline key, tile label, prefix, suffix)
    TILES = (
        ("fare_summary", "trips", "Trips analysed", "", ""),
        ("daily_trips", "mean_daily_trips", "Trips per day", "", ""),
        ("trips_by_hour", "peak_hour", "Peak hour", "", ":00"),
        ("fare_summary", "fare_mean", "Mean fare", "$", ""),
        ("fare_summary", "fare_median", "Median fare", "$", ""),
        ("fare_model", "per_mile_usd", "Fare per extra mile", "$", ""),
        ("wait_time", "wait_median_min", "Median wait", "", " min"),
        ("passengers", "passengers_per_trip", "Passengers per trip", "", ""),
        ("zone_earnings", "pay_per_trip_hour", "Driver pay per trip-hour", "$", ""),
    )

    def _header(self, report: Report) -> str:
        tiles = []
        for key, field_name, label, prefix, suffix in self.TILES:
            result = report.result(key)
            if result is None or field_name not in result.headline:
                continue
            value = format_value(result.headline[field_name])
            tiles.append(
                f'<div class="tile"><div class="label">{html.escape(label)}</div>'
                f'<div class="value">{prefix}{html.escape(value)}{suffix}</div></div>'
            )
        title = html.escape(f"{report.source_label} - {report.period}")
        return (
            "<!doctype html><html lang='en'><head><meta charset='utf-8'>"
            f"<meta name='viewport' content='width=device-width'><title>{title}</title>"
            f"<style>{_CSS}</style></head><body><main>"
            f"<h1>{title}</h1><p class='muted'>{report.rows_out:,} trips analysed out of "
            f"{report.rows_in:,} records.</p><section class='tiles'>{''.join(tiles)}</section>"
        )

    def _cleaning(self, report: Report) -> str:
        rows = "".join(
            f"<tr><td>{html.escape(c.name)}</td><td>{html.escape(c.description)}</td>"
            f"<td class='num'>{c.removed:,}</td></tr>"
            for c in report.cleaning
        )
        return (
            "<details><summary>Cleaning steps</summary><table><thead><tr><th>step</th>"
            f"<th>rule</th><th>rows removed</th></tr></thead><tbody>{rows}</tbody></table>"
            "</details>"
        )

    def _section(self, result: AnalysisResult, chart: Path | None, out_dir: Path) -> str:
        facts = "".join(
            f"<li><b>{html.escape(k)}</b>: {html.escape(format_value(v))}</li>"
            for k, v in result.headline.items()
        )
        note = f"<p class='note'>{html.escape(result.note)}</p>" if result.note else ""
        image = ""
        if chart is not None:
            encoded = base64.b64encode(chart.read_bytes()).decode("ascii")
            image = f"<img alt='{html.escape(result.title)}' src='data:image/png;base64,{encoded}'>"
        columns, rows = table_rows(result.table)
        table = ""
        if rows:
            head = "".join(f"<th>{html.escape(c)}</th>" for c in columns)
            body = "".join(
                "<tr>" + "".join(f"<td>{html.escape(v)}</td>" for v in row) + "</tr>"
                for row in rows
            )
            table = (
                "<details><summary>Data table</summary><table><thead><tr>"
                f"{head}</tr></thead><tbody>{body}</tbody></table></details>"
            )
        return (
            f"<section class='card' id='{result.key}'><h2>{html.escape(result.title)}</h2>"
            f"<p class='muted'>{html.escape(result.question)}</p><ul>{facts}</ul>{note}"
            f"{image}{table}</section>"
        )

    def _unavailable(self, results: list[AnalysisResult]) -> str:
        items = "".join(
            f"<li><b>{html.escape(r.title)}</b> - {html.escape(r.note)}</li>" for r in results
        )
        return (
            "<section class='card'><h2>Not answerable from this source</h2>"
            f"<ul>{items}</ul></section>"
        )

    def _footer(self, report: Report) -> str:
        return (
            "<footer class='muted'>Data: NYC Taxi &amp; Limousine Commission trip records "
            "(public, NYC Open Data terms).</footer></main></body></html>"
        )


_CSS = """
:root{--surface:#fcfcfb;--card:#ffffff;--ink:#0b0b0b;--muted:#52514e;--line:#e4e3df;
--accent:#2a78d6}
@media (prefers-color-scheme: dark){:root{--surface:#1a1a19;--card:#232321;--ink:#fff;
--muted:#c3c2b7;--line:#383835;--accent:#3987e5} img{background:#fcfcfb}}
*{box-sizing:border-box}body{margin:0;background:var(--surface);color:var(--ink);
font:15px/1.45 system-ui,-apple-system,Segoe UI,sans-serif}
main{max-width:1080px;margin:0 auto;padding:32px 20px}h1{margin:0 0 4px;font-size:26px}
h2{margin:0 0 4px;font-size:18px}.muted{color:var(--muted)}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:12px;
margin:20px 0}.tile{background:var(--card);border:1px solid var(--line);border-radius:8px;
padding:12px 14px}.label{color:var(--muted);font-size:12.5px}
.value{font-size:22px;font-weight:600;margin-top:2px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:18px;
margin:16px 0}.card img{width:100%;height:auto;border-radius:6px;margin-top:8px}
.note{border-left:3px solid var(--accent);padding-left:10px;color:var(--muted)}
table{border-collapse:collapse;width:100%;font-size:13px;margin-top:8px;display:block;
overflow-x:auto}th,td{border-bottom:1px solid var(--line);padding:4px 8px;text-align:left;
white-space:nowrap}td.num{text-align:right}summary{cursor:pointer;color:var(--accent);
margin-top:8px}footer{margin-top:24px;font-size:13px}
"""
