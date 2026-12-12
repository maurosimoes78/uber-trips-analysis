from __future__ import annotations

import io
import zipfile
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

import pytest

from uber_trips.download import ZONE_LOOKUP_URL, ZONE_SHAPES_URL, Downloader, extract_shapes
from uber_trips.paths import DataPaths
from uber_trips.sources import default_source_factory

from .conftest import MONTH


class FakeResponse:
    def __init__(self, body: bytes, status: int = 200) -> None:
        self._body = body
        self._status = status

    def raise_for_status(self) -> None:
        if self._status != 200:
            raise OSError(f"HTTP {self._status}")

    def iter_content(self, chunk_size: int) -> Iterator[bytes]:
        for start in range(0, len(self._body), 3):
            yield self._body[start : start + 3]


class FakeClient:
    def __init__(self, bodies: dict[str, bytes], status: int = 200) -> None:
        self.bodies = bodies
        self.status = status
        self.requested: list[str] = []

    @contextmanager
    def stream(self, url: str) -> Iterator[FakeResponse]:
        self.requested.append(url)
        yield FakeResponse(self.bodies.get(url, b""), self.status)


def shapes_zip() -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as bundle:
        for ext in ("shp", "shx", "dbf"):
            bundle.writestr(f"taxi_zones/taxi_zones.{ext}", ext.encode())
        bundle.writestr("taxi_zones/readme.txt", b"ignored")
    return buffer.getvalue()


def test_trips_downloads_once_and_names_file_like_tlc(tmp_path: Path) -> None:
    uber = default_source_factory().create("uber")
    client = FakeClient({uber.url(MONTH): b"parquet-bytes"})
    downloader = Downloader(DataPaths(tmp_path), client)
    path = downloader.trips(uber, MONTH)
    assert path == tmp_path / "raw" / "fhvhv_tripdata_2026-10.parquet"
    assert path.read_bytes() == b"parquet-bytes"
    downloader.trips(uber, MONTH)
    assert client.requested == [uber.url(MONTH)]
    downloader.trips(uber, MONTH, force=True)
    assert len(client.requested) == 2


def test_failed_download_leaves_no_file(tmp_path: Path) -> None:
    client = FakeClient({}, status=403)
    target = tmp_path / "raw" / "x.parquet"
    with pytest.raises(OSError):
        Downloader(DataPaths(tmp_path), client).fetch("https://example/x", target)
    assert not target.exists()


def test_zones_fetches_lookup_and_flattens_shapefile(tmp_path: Path) -> None:
    client = FakeClient({ZONE_LOOKUP_URL: b"LocationID,Borough\n", ZONE_SHAPES_URL: shapes_zip()})
    paths = DataPaths(tmp_path)
    Downloader(paths, client).zones()
    assert paths.zone_lookup.read_bytes() == b"LocationID,Borough\n"
    assert sorted(p.name for p in paths.zone_shapes.iterdir()) == [
        "taxi_zones.dbf",
        "taxi_zones.shp",
        "taxi_zones.shx",
    ]


def test_extract_shapes_is_idempotent(tmp_path: Path) -> None:
    archive = tmp_path / "z.zip"
    archive.write_bytes(shapes_zip())
    extract_shapes(archive, tmp_path / "out")
    extract_shapes(archive, tmp_path / "out")
    assert (tmp_path / "out" / "taxi_zones.shp").read_bytes() == b"shp"
