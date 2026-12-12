from __future__ import annotations

import polars as pl
import pytest

from uber_trips import schema as s
from uber_trips.sources import (
    HighVolumeForHireSource,
    SourceFactory,
    YellowTaxiSource,
    default_source_factory,
)
from uber_trips.synthetic import fhvhv_frame, yellow_frame

from .conftest import MONTH


def test_canonical_columns_and_dtypes_for_every_source() -> None:
    factory = default_source_factory()
    raw = {"fhvhv": fhvhv_frame(MONTH, 50), "yellow": yellow_frame(MONTH, 50)}
    for key in factory.keys:
        source = factory.create(key)
        adapted = source.adapt(raw[source.dataset].lazy()).collect()
        assert adapted.columns == [*s.REQUIRED, *s.OPTIONAL]
        assert dict(adapted.schema) == {c: s.DTYPES[c] for c in adapted.columns}


def test_uber_source_keeps_only_uber_licence() -> None:
    raw = fhvhv_frame(MONTH, 400)
    uber = default_source_factory().create("uber").adapt(raw.lazy()).collect()
    assert uber.height == (raw["hvfhs_license_num"] == "HV0003").sum()
    assert set(uber[s.PROVIDER]) == {"Uber"}


def test_fhvhv_source_names_both_companies() -> None:
    adapted = default_source_factory().create("fhvhv").adapt(fhvhv_frame(MONTH, 400).lazy())
    assert set(adapted.collect()[s.PROVIDER]) == {"Uber", "Lyft"}


def test_fhvhv_total_adds_fees_present_in_the_file() -> None:
    raw = pl.DataFrame(
        {
            "hvfhs_license_num": ["HV0003"],
            "request_datetime": [None],
            "pickup_datetime": [None],
            "dropoff_datetime": [None],
            "PULocationID": [1],
            "DOLocationID": [2],
            "trip_miles": [3.0],
            "base_passenger_fare": [20.0],
            "tolls": [1.0],
            "bcf": [None],  # null fees count as zero
            "sales_tax": [1.5],
            "cbd_congestion_fee": [1.5],
            "tips": [2.0],
            "driver_pay": [15.0],
        }
    )
    source = HighVolumeForHireSource("uber", "Uber", "HV0003")
    row = source.adapt(raw.lazy()).collect().row(0, named=True)
    # congestion_surcharge and airport_fee are absent from this file.
    assert row[s.TOTAL] == pytest.approx(20.0 + 2.0 + 1.0 + 1.5 + 1.5)
    assert row[s.FARE] == 20.0
    assert row[s.TIP] == 2.0
    assert row[s.PASSENGERS] is None


def test_unknown_licence_maps_to_other() -> None:
    raw = fhvhv_frame(MONTH, 5).with_columns(pl.lit("HV0999").alias("hvfhs_license_num"))
    adapted = HighVolumeForHireSource("all", "All", None).adapt(raw.lazy()).collect()
    assert set(adapted[s.PROVIDER]) == {"Other"}


def test_yellow_source_maps_passengers_and_leaves_ride_hailing_fields_null() -> None:
    adapted = YellowTaxiSource().adapt(yellow_frame(MONTH, 30).lazy()).collect()
    assert adapted[s.PASSENGERS].null_count() == 0
    assert adapted[s.REQUEST_AT].null_count() == 30
    assert adapted[s.DRIVER_PAY].null_count() == 30
    assert YellowTaxiSource().capabilities == {s.PASSENGERS}


def test_urls_follow_tlc_naming() -> None:
    source = default_source_factory().create("lyft")
    assert source.url(MONTH).endswith("/trip-data/fhvhv_tripdata_2026-10.parquet")


def test_factory_rejects_unknown_and_duplicate_keys() -> None:
    factory = SourceFactory()
    factory.register("yellow", YellowTaxiSource)
    with pytest.raises(ValueError, match="already registered"):
        factory.register("yellow", YellowTaxiSource)
    with pytest.raises(ValueError, match="choose one of: yellow"):
        factory.create("taxi")
