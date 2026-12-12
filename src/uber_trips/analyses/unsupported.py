"""Business questions the public data cannot answer, stated explicitly.

They run like any other analysis and always come back unavailable, with
the reason and the analysis that answers the closest question. Keeping
them in the report is deliberate: a missing section reads as an oversight,
an explained one reads as a limit of the source.
"""

from __future__ import annotations

import polars as pl

from uber_trips import schema as s
from uber_trips.analyses.base import Analysis, AnalysisContext, AnalysisResult, Headline


class UnrecordedQuestion(Analysis):
    def __init__(
        self, key: str, title: str, question: str, field: str, why: str, instead: str
    ) -> None:
        self.key = key
        self.title = title
        self.question = question
        self.requires = frozenset({field})
        self._why = why
        self._instead = instead

    def _unavailable(self, context: AnalysisContext, missing: list[str]) -> AnalysisResult:
        return self._result(available=False, note=f"{self._why} Instead: {self._instead}")

    def _compute(
        self, frame: pl.DataFrame, context: AnalysisContext
    ) -> tuple[pl.DataFrame, Headline]:  # pragma: no cover - no TLC source records these
        raise NotImplementedError(f"no source provides {sorted(self.requires)}")


def unrecorded_questions() -> list[Analysis]:
    return [
        UnrecordedQuestion(
            "cancellations",
            "Cancellations",
            "How many trips are cancelled?",
            s.CANCELLATION,
            "TLC trip files contain completed trips only; cancelled requests never appear.",
            "rider wait time by hour (wait_time) shows when the dispatch system is strained.",
        ),
        UnrecordedQuestion(
            "driver_ranking",
            "Best and worst drivers",
            "Which drivers perform best and worst?",
            s.DRIVER_ID,
            "Records are de-identified: there is no driver or vehicle identifier.",
            "earnings by pickup zone (zone_earnings) and by company (provider_comparison).",
        ),
        UnrecordedQuestion(
            "rider_ranking",
            "Best and worst riders",
            "Which riders spend or tip the most?",
            s.RIDER_ID,
            "Records are de-identified: there is no rider identifier.",
            "tip rate and fare distribution (fare_summary, fare_distribution).",
        ),
    ]
