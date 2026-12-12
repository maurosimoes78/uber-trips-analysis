from __future__ import annotations

import pytest

from uber_trips.analyses import default_analyses
from uber_trips.analyses.base import Analysis, AnalysisContext
from uber_trips.analyses.unsupported import unrecorded_questions

from .conftest import TripFactory, make_trip


def test_unrecorded_questions_explain_and_point_elsewhere(
    trips: TripFactory, context: AnalysisContext
) -> None:
    keys = {a.key for a in default_analyses()}
    for question in unrecorded_questions():
        result = question.run(trips([make_trip()]), context)
        assert not result.available
        assert "Instead:" in result.note
        # The suggested replacement analysis must exist in the report.
        suggested = [k for k in keys if f"({k}" in result.note or f"{k})" in result.note]
        assert suggested, result.note


def test_analysis_keys_are_unique() -> None:
    keys = [a.key for a in default_analyses()]
    assert len(keys) == len(set(keys))


@pytest.mark.parametrize("analysis", default_analyses(), ids=lambda a: a.key)
def test_every_analysis_states_its_business_question(analysis: object) -> None:
    assert str(getattr(analysis, "question", "")).endswith("?")


@pytest.mark.parametrize(
    "analysis", [a for a in default_analyses() if a.needs_trips], ids=lambda a: a.key
)
def test_empty_month_is_unavailable_not_a_crash(
    analysis: Analysis, trips: TripFactory, context: AnalysisContext
) -> None:
    empty = trips([make_trip()]).clear()
    result = analysis.run(empty, context)
    assert not result.available
