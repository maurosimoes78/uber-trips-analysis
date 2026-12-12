"""Deterministic synthetic TLC-shaped data for tests, CI and offline demos.

Writes files with the same names and raw columns as the real TLC releases
(a few zones laid out as squares), so the whole pipeline — download paths
aside — runs unchanged against them. Never used for reported results.
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from datetime import timedelta
from pathlib import Path

import numpy as np
import polars as pl
import shapefile  # pyshp

from uber_trips.months import Month
from uber_trips.paths import DataPaths

#: (zone id, borough, zone name) of the synthetic city: a 3x2 grid of squares.
ZONES: tuple[tuple[int, str, str], ...] = (
    (1, "Manhattan", "Midtown"),
    (2, "Manhattan", "Downtown"),
    (3, "Brooklyn", "Williamsburg"),
    (4, "Brooklyn", "Park Slope"),
    (5, "Queens", "JFK Airport"),
    (6, "Queens", "Astoria"),
    # Like TLC id 265: a lookup row with no polygon on the map.
    (7, "N/A", "Outside of NYC"),
)


def _trips(rng: np.random.Generator, month: Month, rows: int) -> dict[str, np.ndarray]:
    seconds = int((month.end - month.start).total_seconds())
    # Two daily peaks (08h and 18h) so hourly charts have a shape.
    hour = rng.choice(24, size=rows, p=_hour_weights())
    day = rng.integers(0, seconds // 86400, size=rows)
    offset = day * 86400 + hour * 3600 + rng.integers(0, 3600, size=rows)
    miles = np.round(rng.gamma(2.0, 2.0, size=rows) + 0.2, 2)
    minutes = miles * rng.uniform(2.5, 5.0, size=rows) + rng.uniform(2, 8, size=rows)
    fare = np.round(2.5 + 1.8 * miles + 0.6 * minutes + rng.normal(0, 1.5, size=rows), 2)
    return {
        "offset": offset,
        "minutes": minutes,
        "miles": miles,
        "fare": np.clip(fare, 3.0, None),
        "tip": np.where(rng.random(rows) < 0.3, np.round(fare * 0.15, 2), 0.0),
        "pu": rng.integers(1, len(ZONES) + 1, size=rows),
        "do": rng.integers(1, len(ZONES) + 1, size=rows),
        "wait": rng.gamma(2.0, 2.2, size=rows),
    }


def _hour_weights() -> np.ndarray:
    hours = np.arange(24)
    weights = 0.3 + np.exp(-((hours - 8) ** 2) / 4.0) + 1.3 * np.exp(-((hours - 18) ** 2) / 6.0)
    return np.asarray(weights / weights.sum())


def fhvhv_frame(month: Month, rows: int, seed: int = 0) -> pl.DataFrame:
    rng = np.random.default_rng(seed)
    t = _trips(rng, month, rows)
    pickup = [month.start + timedelta(seconds=int(o)) for o in t["offset"]]
    dropoff = [p + timedelta(minutes=float(m)) for p, m in zip(pickup, t["minutes"], strict=True)]
    request = [p - timedelta(minutes=float(w)) for p, w in zip(pickup, t["wait"], strict=True)]
    company = rng.choice(["HV0003", "HV0005"], size=rows, p=[0.7, 0.3])
    return pl.DataFrame(
        {
            "hvfhs_license_num": company,
            "dispatching_base_num": np.where(company == "HV0003", "B03404", "B03406"),
            "request_datetime": request,
            "pickup_datetime": pickup,
            "dropoff_datetime": dropoff,
            "PULocationID": t["pu"].astype(np.int32),
            "DOLocationID": t["do"].astype(np.int32),
            "trip_miles": t["miles"],
            "trip_time": (t["minutes"] * 60).astype(np.int64),
            "base_passenger_fare": t["fare"],
            "tolls": np.zeros(rows),
            "bcf": np.round(t["fare"] * 0.025, 2),
            "sales_tax": np.round(t["fare"] * 0.088, 2),
            "congestion_surcharge": np.full(rows, 2.75),
            "airport_fee": np.zeros(rows),
            "tips": t["tip"],
            "driver_pay": np.round(t["fare"] * 0.75, 2),
            "shared_request_flag": np.full(rows, "N"),
            "shared_match_flag": np.full(rows, "N"),
        }
    ).with_columns(pl.col("^.*_datetime$").cast(pl.Datetime("us")))


def yellow_frame(month: Month, rows: int, seed: int = 0) -> pl.DataFrame:
    rng = np.random.default_rng(seed)
    t = _trips(rng, month, rows)
    pickup = [month.start + timedelta(seconds=int(o)) for o in t["offset"]]
    dropoff = [p + timedelta(minutes=float(m)) for p, m in zip(pickup, t["minutes"], strict=True)]
    return pl.DataFrame(
        {
            "VendorID": np.ones(rows, dtype=np.int32),
            "tpep_pickup_datetime": pickup,
            "tpep_dropoff_datetime": dropoff,
            "passenger_count": rng.choice([1, 1, 1, 2, 3], size=rows).astype(np.int64),
            "trip_distance": t["miles"],
            "PULocationID": t["pu"].astype(np.int32),
            "DOLocationID": t["do"].astype(np.int32),
            "fare_amount": t["fare"],
            "tip_amount": t["tip"],
            "total_amount": np.round(t["fare"] + t["tip"] + 3.5, 2),
        }
    ).with_columns(pl.col("^tpep_.*$").cast(pl.Datetime("us")))


def write_zones(paths: DataPaths) -> None:
    paths.raw.mkdir(parents=True, exist_ok=True)
    pl.DataFrame(
        {
            "LocationID": [z[0] for z in ZONES],
            "Borough": [z[1] for z in ZONES],
            "Zone": [z[2] for z in ZONES],
            "service_zone": ["Yellow Zone"] * len(ZONES),
        }
    ).write_csv(paths.zone_lookup)
    paths.zone_shapes.mkdir(parents=True, exist_ok=True)
    with shapefile.Writer(str(paths.zone_shapes / "taxi_zones"), shapeType=shapefile.POLYGON) as w:
        w.field("LocationID", "N")
        for index, (zone_id, borough, _) in enumerate(ZONES):
            if borough == "N/A":
                continue
            x, y = (index % 3) * 1000.0, (index // 3) * 1000.0
            w.poly([[(x, y), (x, y + 1000), (x + 1000, y + 1000), (x + 1000, y), (x, y)]])
            w.record(zone_id)


def write_dataset(root: Path, months: Sequence[Month], rows: int = 20_000) -> DataPaths:
    """Write zones plus one fhvhv and one yellow file per month under `root`."""
    paths = DataPaths(root)
    write_zones(paths)
    for seed, month in enumerate(months):
        fhvhv_frame(month, rows, seed).write_parquet(paths.raw / f"fhvhv_tripdata_{month}.parquet")
        yellow_frame(month, rows // 4, seed).write_parquet(
            paths.raw / f"yellow_tripdata_{month}.parquet"
        )
    return paths


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="write a synthetic TLC-shaped dataset")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--month", type=Month.parse, required=True)
    parser.add_argument("--months", type=int, default=1, help="months ending at --month")
    parser.add_argument("--rows", type=int, default=20_000)
    args = parser.parse_args(argv)
    write_dataset(args.out, args.month.trailing(args.months), args.rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
