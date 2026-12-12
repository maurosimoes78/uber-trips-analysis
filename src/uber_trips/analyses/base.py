"""The analysis contract.

Every business question is one `Analysis` — a **Strategy** the report runs
without knowing what it computes. `Analysis.run` is a **Template Method**:
the capability check and the "not available in this source" answer are
written once here; subclasses only implement `_compute`.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

import polars as pl

Headline = dict[str, float | int | str]


def number(value: Any) -> float:
    """A polars scalar as a float (they are typed as a wide union); None counts as 0."""
    return 0.0 if value is None else float(value)


@dataclass(frozen=True)
class AnalysisContext:
    source_label: str
    #: Optional canonical columns (and recorded fields) the source really has.
    capabilities: frozenset[str]
    #: What the source's fare column includes, printed with the fare results.
    fare_definition: str = ""
    #: TLC zone lookup (``zone_id``, ``borough``, ``zone``), when loaded.
    zones: pl.DataFrame | None = None
    #: One row per month for the seasonality view, when collected.
    monthly: pl.DataFrame | None = None


@dataclass(frozen=True)
class AnalysisResult:
    key: str
    title: str
    question: str
    table: pl.DataFrame = field(default_factory=pl.DataFrame)
    headline: Headline = field(default_factory=dict)
    note: str = ""
    available: bool = True


class Analysis(ABC):
    key: str
    title: str
    question: str
    #: Capabilities the source must have for the question to be answerable.
    requires: frozenset[str] = frozenset()
    #: False for analyses that read only the context (e.g. month-level aggregates).
    needs_trips: bool = True

    def run(self, frame: pl.DataFrame, context: AnalysisContext) -> AnalysisResult:
        missing = sorted(self.requires - context.capabilities)
        if missing:
            return self._unavailable(context, missing)
        if self.needs_trips and frame.is_empty():
            return self._result(available=False, note="no trips left after cleaning.")
        reason = self._precondition(frame, context)
        if reason:
            return self._result(available=False, note=reason)
        table, headline = self._compute(frame, context)
        return self._result(table=table, headline=headline, note=self._note(context))

    def _precondition(self, frame: pl.DataFrame, context: AnalysisContext) -> str:
        """Hook: a non-empty string explains why the analysis cannot run."""
        return ""

    def _note(self, context: AnalysisContext) -> str:
        """Hook: a caveat printed next to the result."""
        return ""

    def _unavailable(self, context: AnalysisContext, missing: list[str]) -> AnalysisResult:
        fields = ", ".join(missing)
        return self._result(
            available=False,
            note=f"{context.source_label} does not record: {fields}.",
        )

    @abstractmethod
    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]: ...

    def _result(
        self,
        *,
        table: pl.DataFrame | None = None,
        headline: Headline | None = None,
        note: str = "",
        available: bool = True,
    ) -> AnalysisResult:
        return AnalysisResult(
            key=self.key,
            title=self.title,
            question=self.question,
            table=table if table is not None else pl.DataFrame(),
            headline=headline or {},
            note=note,
            available=available,
        )


class ZoneAnalysis(Analysis):
    """Analyses that need the zone lookup to name boroughs and zones."""

    def _precondition(self, frame: pl.DataFrame, context: AnalysisContext) -> str:
        return "" if context.zones is not None else "zone lookup table not loaded."

    @staticmethod
    def zones(context: AnalysisContext) -> pl.DataFrame:
        assert context.zones is not None  # guaranteed by _precondition
        return context.zones
