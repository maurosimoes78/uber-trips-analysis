"""Where raw data, cached aggregates and reports live on disk."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

DATA_DIR_ENV = "UBER_TRIPS_DATA_DIR"


@dataclass(frozen=True)
class DataPaths:
    root: Path

    @classmethod
    def from_env(cls, default: str | Path = "data") -> DataPaths:
        return cls(Path(os.environ.get(DATA_DIR_ENV, str(default))))

    @property
    def raw(self) -> Path:
        return self.root / "raw"

    @property
    def zone_lookup(self) -> Path:
        return self.raw / "taxi_zone_lookup.csv"

    @property
    def zone_archive(self) -> Path:
        return self.raw / "taxi_zones.zip"

    @property
    def zone_shapes(self) -> Path:
        """Directory holding the extracted ``taxi_zones.shp`` and its siblings."""
        return self.raw / "taxi_zones"

    @property
    def cache(self) -> Path:
        return self.root / "cache"
