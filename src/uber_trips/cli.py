"""Command line: ``uber-trips download`` and ``uber-trips run``."""

from __future__ import annotations

import argparse
import logging
import sys
import time
from collections.abc import Sequence
from pathlib import Path

from uber_trips.app import StudyOptions, run_study
from uber_trips.download import Downloader
from uber_trips.months import Month
from uber_trips.paths import DataPaths
from uber_trips.sources import default_source_factory


def _parser() -> argparse.ArgumentParser:
    sources = default_source_factory().keys
    parser = argparse.ArgumentParser(prog="uber-trips", description=__doc__)
    parser.add_argument(
        "--data-dir", type=Path, help="data root (default: $UBER_TRIPS_DATA_DIR or ./data)"
    )
    parser.add_argument("-v", "--verbose", action="store_true")
    commands = parser.add_subparsers(dest="command", required=True)

    download = commands.add_parser("download", help="fetch trip records and zone files")
    download.add_argument("--source", choices=sources, default="uber")
    download.add_argument("--month", type=Month.parse, required=True, help="YYYY-MM")
    download.add_argument("--force", action="store_true", help="download even if present")

    run = commands.add_parser("run", help="clean, analyse, chart and write the report")
    run.add_argument("--source", choices=sources, default="uber")
    run.add_argument("--month", type=Month.parse, required=True, help="YYYY-MM")
    run.add_argument("--out", type=Path, help="output folder (default: reports/<source>)")
    run.add_argument(
        "--season-months",
        type=int,
        default=0,
        help="months of history for the seasonality view (e.g. 12)",
    )
    run.add_argument("--sample", type=float, help="analyse a random fraction of trips")
    run.add_argument("--offline", action="store_true", help="use files already on disk only")
    run.add_argument(
        "--keep-season-raw",
        action="store_true",
        help="keep the raw files fetched for the seasonality view",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    logging.basicConfig(format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    if args.verbose:
        logging.getLogger("uber_trips").setLevel(logging.INFO)
    paths = DataPaths(args.data_dir) if args.data_dir else DataPaths.from_env()

    if args.command == "download":
        source = default_source_factory().create(args.source)
        downloader = Downloader(paths)
        downloader.zones(force=args.force)
        print(downloader.trips(source, args.month, force=args.force))
        return 0

    options = StudyOptions(
        source=args.source,
        season_months=args.season_months,
        sample_fraction=args.sample,
        download=not args.offline,
        keep_season_raw=args.keep_season_raw,
    )
    out_dir = args.out or Path("reports") / args.source
    started = time.perf_counter()
    state = run_study(options, args.month, paths, out_dir)
    assert state.report is not None
    report = state.report
    print(
        f"{report.source_label} {report.period}: {report.rows_out:,} trips "
        f"({len(report.available)} analyses, {len(report.unavailable)} not answerable) "
        f"in {time.perf_counter() - started:.1f}s"
    )
    for path in state.outputs:
        print(f"  {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
