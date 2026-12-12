"""The canonical trip schema every source is adapted to.

Analyses only ever see these column names, so adding a new data source means
writing one adapter, not touching any analysis.
"""

from __future__ import annotations

from typing import Final

import polars as pl

# Columns produced by every source adapter.
PICKUP_AT: Final = "pickup_at"
DROPOFF_AT: Final = "dropoff_at"
PU_ZONE: Final = "pu_zone_id"
DO_ZONE: Final = "do_zone_id"
DISTANCE_MI: Final = "distance_mi"
FARE: Final = "fare"
TIP: Final = "tip"
TOTAL: Final = "total"
PROVIDER: Final = "provider"

# Optional columns: a source that lacks the field fills them with nulls and
# does not advertise them in its capabilities.
REQUEST_AT: Final = "request_at"
PASSENGERS: Final = "passengers"
DRIVER_PAY: Final = "driver_pay"

# Fields no public TLC dataset records (trip files hold completed trips only
# and are de-identified). Analyses that need them report why they cannot run.
CANCELLATION: Final = "cancellation_status"
DRIVER_ID: Final = "driver_id"
RIDER_ID: Final = "rider_id"

# Derived by the cleaning pipeline.
DURATION_MIN: Final = "duration_min"
WAIT_MIN: Final = "wait_min"
HOUR: Final = "hour"
WEEKDAY: Final = "weekday"
DATE: Final = "date"

# Zone attributes joined from the TLC lookup table.
PU_BOROUGH: Final = "pu_borough"
DO_BOROUGH: Final = "do_borough"

REQUIRED: Final[tuple[str, ...]] = (
    PICKUP_AT,
    DROPOFF_AT,
    PU_ZONE,
    DO_ZONE,
    DISTANCE_MI,
    FARE,
    TIP,
    TOTAL,
    PROVIDER,
)
OPTIONAL: Final[tuple[str, ...]] = (REQUEST_AT, PASSENGERS, DRIVER_PAY)

DTYPES: Final[dict[str, pl.DataType]] = {
    PICKUP_AT: pl.Datetime("us"),
    DROPOFF_AT: pl.Datetime("us"),
    REQUEST_AT: pl.Datetime("us"),
    PU_ZONE: pl.Int32(),
    DO_ZONE: pl.Int32(),
    DISTANCE_MI: pl.Float64(),
    FARE: pl.Float64(),
    TIP: pl.Float64(),
    TOTAL: pl.Float64(),
    PASSENGERS: pl.Int32(),
    DRIVER_PAY: pl.Float64(),
    PROVIDER: pl.String(),
}

WEEKDAY_NAMES: Final[tuple[str, ...]] = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
