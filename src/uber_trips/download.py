"""Fetch TLC trip records and the taxi-zone reference files.

The files are public (no account, no key) and are never committed: a month
of high-volume for-hire trips is ~500 MB.
"""

from __future__ import annotations

import logging
import zipfile
from collections.abc import Iterator
from contextlib import AbstractContextManager
from pathlib import Path
from typing import Protocol

import requests

from uber_trips.months import Month
from uber_trips.paths import DataPaths
from uber_trips.sources import TripSource

ZONE_LOOKUP_URL = "https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv"
ZONE_SHAPES_URL = "https://d37ci6vzurychx.cloudfront.net/misc/taxi_zones.zip"
_CHUNK = 1 << 20

log = logging.getLogger(__name__)


class ByteStream(Protocol):
    """The part of an HTTP response the downloader relies on."""

    def raise_for_status(self) -> None: ...

    def iter_content(self, chunk_size: int) -> Iterator[bytes]: ...


class HttpClient(Protocol):
    """Strategy for transport, so tests never touch the network."""

    def stream(self, url: str) -> AbstractContextManager[ByteStream]: ...


class RequestsClient:
    def __init__(self, timeout_s: float = 60.0) -> None:
        self._timeout_s = timeout_s

    def stream(self, url: str) -> AbstractContextManager[ByteStream]:
        return requests.get(url, stream=True, timeout=self._timeout_s)


class Downloader:
    def __init__(self, paths: DataPaths, client: HttpClient | None = None) -> None:
        self._paths = paths
        self._client = client or RequestsClient()

    def fetch(self, url: str, target: Path, *, force: bool = False) -> Path:
        """Download `url` to `target` unless it is already there.

        Writes to a ``.part`` file first so an interrupted transfer never
        leaves a truncated file that looks complete.
        """
        if target.exists() and not force:
            log.info("cached %s", target.name)
            return target
        target.parent.mkdir(parents=True, exist_ok=True)
        partial = target.with_name(target.name + ".part")
        with self._client.stream(url) as response:
            response.raise_for_status()
            with partial.open("wb") as handle:
                for chunk in response.iter_content(chunk_size=_CHUNK):
                    handle.write(chunk)
        partial.replace(target)
        log.info("downloaded %s (%.1f MB)", target.name, target.stat().st_size / 1e6)
        return target

    def trips(self, source: TripSource, month: Month, *, force: bool = False) -> Path:
        return self.fetch(source.url(month), self.trip_file(source, month), force=force)

    def trip_file(self, source: TripSource, month: Month) -> Path:
        return self._paths.raw / source.file_name(month)

    def zones(self, *, force: bool = False) -> None:
        self.fetch(ZONE_LOOKUP_URL, self._paths.zone_lookup, force=force)
        archive = self.fetch(ZONE_SHAPES_URL, self._paths.zone_archive, force=force)
        if force or not self._paths.zone_shapes.exists():
            extract_shapes(archive, self._paths.zone_shapes)


def extract_shapes(archive: Path, target: Path) -> None:
    """Flatten the shapefile members into `target` (the zip nests a folder)."""
    target.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive) as bundle:
        for member in bundle.infolist():
            name = Path(member.filename).name
            if member.is_dir() or not name.startswith("taxi_zones."):
                continue
            (target / name).write_bytes(bundle.read(member))
