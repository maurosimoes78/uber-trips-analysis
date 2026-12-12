"""Calendar-month value object: TLC publishes one file per month."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime

_PATTERN = re.compile(r"^(\d{4})-(\d{2})$")


@dataclass(frozen=True, order=True)
class Month:
    year: int
    month: int

    def __post_init__(self) -> None:
        if not 1 <= self.month <= 12:
            raise ValueError(f"month must be in 1..12, got {self.month}")

    @classmethod
    def parse(cls, text: str) -> Month:
        match = _PATTERN.match(text.strip())
        if match is None:
            raise ValueError(f"expected YYYY-MM, got {text!r}")
        return cls(int(match.group(1)), int(match.group(2)))

    def __str__(self) -> str:
        return f"{self.year:04d}-{self.month:02d}"

    @property
    def start(self) -> datetime:
        return datetime(self.year, self.month, 1)

    @property
    def end(self) -> datetime:
        """Exclusive upper bound: the first instant of the next month."""
        return self.shift(1).start

    def shift(self, months: int) -> Month:
        index = self.year * 12 + (self.month - 1) + months
        return Month(index // 12, index % 12 + 1)

    def trailing(self, count: int) -> list[Month]:
        """The `count` months ending at (and including) this one, oldest first."""
        if count < 1:
            raise ValueError("count must be positive")
        return [self.shift(offset) for offset in range(1 - count, 1)]
