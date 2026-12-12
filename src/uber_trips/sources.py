"""Trip-record sources and the factory that builds them.

Each TLC dataset has its own column names and fee breakdown. A `TripSource`
is an **Adapter** from one raw layout to the canonical schema in
`uber_trips.schema`; `SourceFactory` is a **Factory** (a registry of
constructors) so the CLI and the notebook pick a source by name only.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Callable, Iterable
from typing import ClassVar

import polars as pl

from uber_trips import schema as s
from uber_trips.months import Month

TLC_BASE_URL = "https://d37ci6vzurychx.cloudfront.net/trip-data"


class TripSource(ABC):
    """Adapter from a raw TLC layout to the canonical trip schema."""

    #: Short name used on the command line and in report folders.
    key: str
    #: Human-readable name used in charts and reports.
    label: str
    #: TLC file prefix, e.g. ``fhvhv`` for ``fhvhv_tripdata_2026-10.parquet``.
    dataset: str
    #: Optional canonical columns this source really fills.
    capabilities: frozenset[str]
    #: What the canonical fare and tip mean for this source.
    fare_definition: str

    def file_name(self, month: Month) -> str:
        return f"{self.dataset}_tripdata_{month}.parquet"

    def url(self, month: Month) -> str:
        return f"{TLC_BASE_URL}/{self.file_name(month)}"

    def adapt(self, raw: pl.LazyFrame) -> pl.LazyFrame:
        """Template Method: filter rows, map columns, then conform the result.

        Subclasses provide the two variable steps (`_filter`, `_columns`);
        conforming to the canonical dtypes and null-filling the optional
        columns a source does not have is common to all of them.
        """
        available = set(raw.collect_schema().names())
        mapped = self._filter(raw).select(self._columns(available))
        return conform(mapped)

    def _filter(self, raw: pl.LazyFrame) -> pl.LazyFrame:
        return raw

    @abstractmethod
    def _columns(self, available: set[str]) -> list[pl.Expr]:
        """Expressions producing canonical columns from the raw ones."""


def _sum_present(columns: Iterable[str], available: set[str]) -> pl.Expr:
    """Null-safe sum of the fee columns a given month actually has.

    Fees come and go (the CBD congestion fee started in January 2025), so a
    fixed list would break on older files.
    """
    present = [pl.col(name).fill_null(0.0) for name in columns if name in available]
    if not present:
        return pl.lit(0.0)
    return pl.sum_horizontal(present)


def conform(frame: pl.LazyFrame) -> pl.LazyFrame:
    names = set(frame.collect_schema().names())
    missing = [pl.lit(None, dtype=s.DTYPES[c]).alias(c) for c in s.OPTIONAL if c not in names]
    ordered = [*s.REQUIRED, *s.OPTIONAL]
    return frame.with_columns(missing).select(pl.col(c).cast(s.DTYPES[c]) for c in ordered)


class HighVolumeForHireSource(TripSource):
    """High-volume for-hire vehicles (Uber, Lyft): the ``fhvhv`` dataset.

    ``license_number`` restricts the rows to one company (``HV0003`` is Uber,
    ``HV0005`` is Lyft); ``None`` keeps both.
    """

    dataset = "fhvhv"
    capabilities = frozenset({s.REQUEST_AT, s.DRIVER_PAY})
    fare_definition = "Fare is the base passenger fare, before tolls, taxes, surcharges and tips."
    #: TLC licence numbers of the high-volume companies.
    COMPANIES: ClassVar[dict[str, str]] = {
        "HV0002": "Juno",
        "HV0003": "Uber",
        "HV0004": "Via",
        "HV0005": "Lyft",
    }
    _FEES = (
        "tolls",
        "bcf",
        "sales_tax",
        "congestion_surcharge",
        "airport_fee",
        "cbd_congestion_fee",
    )

    def __init__(self, key: str, label: str, license_number: str | None) -> None:
        self.key = key
        self.label = label
        self._license_number = license_number

    def _filter(self, raw: pl.LazyFrame) -> pl.LazyFrame:
        if self._license_number is None:
            return raw
        return raw.filter(pl.col("hvfhs_license_num") == self._license_number)

    def _columns(self, available: set[str]) -> list[pl.Expr]:
        fare = pl.col("base_passenger_fare")
        tip = pl.col("tips").fill_null(0.0)
        return [
            pl.col("pickup_datetime").alias(s.PICKUP_AT),
            pl.col("dropoff_datetime").alias(s.DROPOFF_AT),
            pl.col("PULocationID").alias(s.PU_ZONE),
            pl.col("DOLocationID").alias(s.DO_ZONE),
            pl.col("trip_miles").alias(s.DISTANCE_MI),
            fare.alias(s.FARE),
            tip.alias(s.TIP),
            (fare + tip + _sum_present(self._FEES, available)).alias(s.TOTAL),
            pl.col("hvfhs_license_num")
            .replace_strict(self.COMPANIES, default="Other")
            .alias(s.PROVIDER),
            pl.col("request_datetime").alias(s.REQUEST_AT),
            pl.col("driver_pay").alias(s.DRIVER_PAY),
        ]


class YellowTaxiSource(TripSource):
    """Street-hail yellow taxis: the only TLC dataset with passenger counts."""

    key = "yellow"
    label = "NYC yellow taxi"
    dataset = "yellow"
    capabilities = frozenset({s.PASSENGERS})
    fare_definition = (
        "Fare is the metered fare before surcharges; tips are recorded for card payments only."
    )

    def _columns(self, available: set[str]) -> list[pl.Expr]:
        return [
            pl.col("tpep_pickup_datetime").alias(s.PICKUP_AT),
            pl.col("tpep_dropoff_datetime").alias(s.DROPOFF_AT),
            pl.col("PULocationID").alias(s.PU_ZONE),
            pl.col("DOLocationID").alias(s.DO_ZONE),
            pl.col("trip_distance").alias(s.DISTANCE_MI),
            pl.col("fare_amount").alias(s.FARE),
            pl.col("tip_amount").fill_null(0.0).alias(s.TIP),
            pl.col("total_amount").alias(s.TOTAL),
            pl.lit("Yellow taxi").alias(s.PROVIDER),
            pl.col("passenger_count").alias(s.PASSENGERS),
        ]


class SourceFactory:
    """Factory: builds a `TripSource` from its key."""

    def __init__(self) -> None:
        self._builders: dict[str, Callable[[], TripSource]] = {}

    def register(self, key: str, builder: Callable[[], TripSource]) -> None:
        if key in self._builders:
            raise ValueError(f"source {key!r} is already registered")
        self._builders[key] = builder

    def create(self, key: str) -> TripSource:
        try:
            return self._builders[key]()
        except KeyError:
            known = ", ".join(sorted(self._builders))
            raise ValueError(f"unknown source {key!r}; choose one of: {known}") from None

    @property
    def keys(self) -> list[str]:
        return sorted(self._builders)


def default_source_factory() -> SourceFactory:
    factory = SourceFactory()
    factory.register("uber", lambda: HighVolumeForHireSource("uber", "Uber (NYC)", "HV0003"))
    factory.register("lyft", lambda: HighVolumeForHireSource("lyft", "Lyft (NYC)", "HV0005"))
    factory.register("fhvhv", lambda: HighVolumeForHireSource("fhvhv", "Uber + Lyft (NYC)", None))
    factory.register("yellow", YellowTaxiSource)
    return factory
