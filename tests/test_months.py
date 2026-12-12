from datetime import datetime

import pytest

from uber_trips.months import Month


def test_parse_and_format_round_trip() -> None:
    assert str(Month.parse("2026-03")) == "2026-03"


@pytest.mark.parametrize("text", ["2026-13", "2026-3", "26-03", "march"])
def test_parse_rejects_bad_input(text: str) -> None:
    with pytest.raises(ValueError):
        Month.parse(text)


def test_bounds_cross_year_end() -> None:
    december = Month(2025, 12)
    assert december.start == datetime(2025, 12, 1)
    assert december.end == datetime(2026, 1, 1)


def test_trailing_lists_oldest_first_and_includes_self() -> None:
    months = Month(2026, 2).trailing(4)
    assert [str(m) for m in months] == ["2025-11", "2025-12", "2026-01", "2026-02"]


def test_trailing_requires_positive_count() -> None:
    with pytest.raises(ValueError):
        Month(2026, 2).trailing(0)
