"""TLC taxi zones: the lookup table and the polygon shapes for maps."""

from __future__ import annotations

from dataclasses import dataclass
from itertools import pairwise
from pathlib import Path

import polars as pl
import shapefile  # pyshp

ZONE_ID = "zone_id"
BOROUGH = "borough"
ZONE = "zone"
#: Lookup boroughs that are not places: id 264 "Unknown" and id 265 "Outside of NYC".
UNMAPPED_BOROUGHS = ("Unknown", "N/A")


def load_lookup(path: Path) -> pl.DataFrame:
    """Zone id -> borough and zone name; ids 264/265 are 'Unknown'/'Outside of NYC'."""
    return pl.read_csv(path).select(
        pl.col("LocationID").cast(pl.Int32).alias(ZONE_ID),
        pl.col("Borough").fill_null("Unknown").alias(BOROUGH),
        pl.col("Zone").fill_null("Unknown").alias(ZONE),
    )


@dataclass(frozen=True)
class ZoneShape:
    zone_id: int
    #: Polygon rings in the shapefile's projected coordinates (NY State Plane, feet).
    rings: tuple[tuple[tuple[float, float], ...], ...]


def load_shapes(directory: Path) -> list[ZoneShape]:
    reader = shapefile.Reader(str(directory / "taxi_zones.shp"))
    try:
        fields = [field[0] for field in reader.fields[1:]]
        id_index = fields.index("LocationID")
        shapes = []
        for record in reader.iterShapeRecords():
            points = record.shape.points
            bounds = [*record.shape.parts, len(points)]
            rings = tuple(
                tuple((float(x), float(y)) for x, y in points[a:b]) for a, b in pairwise(bounds)
            )
            shapes.append(ZoneShape(int(record.record[id_index]), rings))
        return shapes
    finally:
        reader.close()
