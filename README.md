# NYC ride-hailing trips: a descriptive analysis

[![CI](https://github.com/maurosimoes78/uber-trips-analysis/actions/workflows/ci.yml/badge.svg)](https://github.com/maurosimoes78/uber-trips-analysis/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%20|%203.12-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

I wanted to answer the questions an operations or pricing analyst at a ride-hailing
company asks first — *when do people ride, what does a trip cost, how long do riders
wait, where do trips start and end, what changes across the year* — on real data, and
to be explicit about the questions the data **cannot** answer.

The data is the public [NYC Taxi & Limousine Commission trip records](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page).
The main study covers **every Uber trip in New York City in October 2026: 16.3 million
trips**, with 12 months of history for seasonality, Uber vs Lyft, and the yellow taxi
dataset for the one thing ride-hailing records do not have — passenger counts.

**Deliverables:** a Python package (`uber_trips`, built on polars), a reproducible
notebook, saved charts, a self-contained HTML dashboard per dataset, a CLI, 110+ pytest
tests, and CI that also re-checks the numbers on a real TLC month.

| Dashboard | Notebook | Markdown report |
|---|---|---|
| [`reports/uber/dashboard.html`](reports/uber/dashboard.html) | [`notebooks/uber_trips_analysis.ipynb`](notebooks/uber_trips_analysis.ipynb) | [`reports/uber/summary.md`](reports/uber/summary.md) |
| [`reports/fhvhv/dashboard.html`](reports/fhvhv/dashboard.html) (Uber + Lyft) | | [`reports/fhvhv/summary.md`](reports/fhvhv/summary.md) |
| [`reports/yellow/dashboard.html`](reports/yellow/dashboard.html) (yellow taxi) | | [`reports/yellow/summary.md`](reports/yellow/summary.md) |

The dashboards are single HTML files with the charts inlined: download one and open it
in a browser (GitHub shows HTML as source).

## Results (October 2026)

All figures below were produced by `uber-trips run` on the full month; the exact values
are in each report's `summary.json`.

### Demand: when do people ride?

![Trips by weekday and hour](reports/uber/charts/weekday_hour.png)

- **524,600 Uber trips per day** on average. The busiest day was **Saturday 31 October
  (Halloween) with 715,500 trips**; the quietest, Monday 5 October, had 417,200.
- The daily peak is **18:00 (31,000 trips/day on average)**; the trough is 03:00 (7,500).
- The single busiest weekly slot is **Saturday 23:00 (37,600 trips)**. The heatmap shows
  a sharp 08:00 peak on weekday mornings, and Friday and Saturday evenings staying busy
  past midnight.
- Saturday is the busiest weekday and Monday the quietest.

![Trips per day](reports/uber/charts/daily_trips.png)

**Passengers.** Ride-hailing records do not carry a passenger count, so the passenger
questions are answered on the yellow-taxi data: **1.23 passengers per trip, 83.5% of
trips with a single rider** (on the 70.4% of trips whose count was filled in), with
passengers peaking at 18:00.

### Fares: what does a trip cost?

![Fare by distance](reports/uber/charts/fare_by_distance.png)

| Uber, October 2026 | value |
|---|---:|
| Mean base fare | **$29.43** |
| Median base fare | $20.61 (10th-90th percentile: $8.41-$60.30) |
| Mean amount paid (fees, taxes and tips included) | $36.93 |
| Mean distance / duration | 4.96 mi / 20.6 min |
| Fare per mile / per minute (aggregate) | $5.94 / $1.43 |
| Trips with a tip / tip as share of fare | 18.3% / 4.4% |

A linear model fitted on all 16.3 M trips, **fare = $1.40 + $2.58 per mile + $0.74 per
minute**, explains **R² = 0.76** of the variance; distance (r = 0.84) is a slightly better
single predictor than duration (r = 0.81). The rest is likely dynamic pricing, airport
and congestion effects, which a two-variable model cannot see. The fare distribution peaks at
$8-10 and has a long tail: 1.8% of trips cost more than $120.

![Fare distribution](reports/uber/charts/fare_distribution.png)

### Waiting: how long until the car arrives?

The ride-hailing records include the request time, so the rider's wait can be measured:
**median 4.5 minutes, 90th percentile 10.6 minutes** (the 1.1% of trips with a
wait outside 0-60 minutes are treated as scheduled rides and left out). By hour of
request, waits are longest in the early morning (**07:00, 5.8 min median**), consistent with
demand ramping up faster than driver supply, and shortest late in the morning.

![Wait time](reports/uber/charts/wait_time.png)

### Geography: where do trips start and end?

![Pickups and drop-offs by zone](reports/uber/charts/zone_activity.png)

- **70.8% of Uber trips stay inside one borough**; Manhattan → Manhattan alone is 25.9%.
- **LaGuardia Airport** is both the top pickup zone (341,000 pickups) and the top
  drop-off zone (356,900 drop-offs).
- **4.6% of trips end in the TLC "Outside of NYC" zone** (or an unknown zone). Those zones
  have no polygon, so the trips count in every total but are not on the maps or in the zone
  pickup, drop-off and earnings rankings (routes to them are kept). Newark Airport has its
  own zone and adds another 0.8% of trips leaving the city.
- The most frequent route is a short hop inside East New York (60,300 trips), followed
  by JFK → outside NYC and LaGuardia → outside NYC.

![Borough flows](reports/uber/charts/borough_flows.png)

### Drivers: where is the work best paid?

Drivers are paid **$65.84 per hour with a rider on board, 76.9% of the base fare**.
By pickup zone (237 zones with at least 5,000 pickups), the best-paid trips start in
**Charleston/Tottenville, Staten Island ($80.90/h)** and the airports; the worst in
**Borough Park, Brooklyn ($56.80/h)**.

![Driver earnings by zone](reports/uber/charts/zone_earnings.png)

### Uber vs Lyft

| | Uber | Lyft |
|---|---:|---:|
| Market share | **71.6%** | 28.4% |
| Fare per mile | $5.94 | $5.54 |
| Median wait | 4.5 min | 4.9 min |
| Driver pay per trip-hour | $65.8 | $63.3 |
| Tip as share of fare | 4.4% | 5.6% |

![Company comparison](reports/fhvhv/charts/provider_comparison.png)

### Seasonality (November 2025 - October 2026)

October 2026 was the busiest month of the year for Uber (**demand index 1.04**) and
August 2026 the quietest (**0.95**), consistent with the summer holiday dip. The mean fare moved
between $26.20 (January) and $29.45 (May). Yellow taxis are far more seasonal
(index 0.85 in August to 1.12 in October), consistent with their dependence on
commuters and tourists in Manhattan.

![Monthly seasonality](reports/uber/charts/monthly_trend.png)

### What the data cannot answer

TLC records are de-identified and contain completed trips only. The report keeps these
questions visible and points to the closest analysis the data supports:

| Question | Why not | Closest answer here |
|---|---|---|
| How many trips are cancelled? | Cancelled requests are never published | Wait time by hour (dispatch strain) |
| Best and worst drivers? | No driver or vehicle id | Driver earnings by pickup zone; Uber vs Lyft |
| Best and worst riders? | No rider id | Tip rate and fare distribution |
| Passengers per Uber trip? | Not recorded for ride-hailing | Yellow-taxi passenger counts |

## Data

| Dataset | Files | Licence |
|---|---|---|
| High-volume for-hire vehicles (Uber, Lyft) | `fhvhv_tripdata_YYYY-MM.parquet`, ~500 MB/month | NYC Open Data terms of use (public, no account) |
| Yellow taxi | `yellow_tripdata_YYYY-MM.parquet`, ~70 MB/month | same |
| Taxi zone lookup and shapes | `taxi_zone_lookup.csv`, `taxi_zones.zip` | same |

Files come from the TLC's public CDN (`d37ci6vzurychx.cloudfront.net`) and are **never
committed**: `uber-trips download` or `uber-trips run` fetch them into `data/` (or
`$UBER_TRIPS_DATA_DIR`). For seasonality only three columns per month are needed, so each
month is reduced to one cached row and its raw file deleted unless `--keep-season-raw` is
passed. I first read those columns with HTTP range requests, which polars supports, but
a year of files means thousands of requests and the CDN starts answering 403 to the
burst; one plain download per file turned out to be the robust choice.

**Cleaning** removes records that cannot be real trips, and every report lists how many
rows each rule removed. For Uber in October 2026 that was 9,302 of 16,273,187 records
(0.06%): 1,466 shorter than a minute or longer than four hours, 3,567 without a positive
distance, 4,266 with a zero, negative (refund) or above-$500 fare, and 3 faster than
80 mph. Yellow-taxi records are messier: 5.4% are removed, zero-distance trips being the largest group.

## Usage

```bash
pip install -e ".[dev]"

uber-trips run --source uber --month 2026-10 --season-months 12   # ~2 min, writes reports/uber
uber-trips run --source fhvhv --month 2026-10                     # Uber + Lyft
uber-trips run --source yellow --month 2026-10                    # yellow taxi
uber-trips run --source uber --month 2026-10 --sample 0.1         # quick look on 10% of trips
uber-trips download --source lyft --month 2026-09                 # just fetch the files
```

The analysis of one month (16 M trips, already on disk) takes about 10 seconds on a
desktop; with a cold cache, `--season-months 12` adds one ~500 MB download per month.

The notebook runs the same pipeline stage by stage. It reads its configuration from
environment variables (`UBER_TRIPS_SOURCE`, `UBER_TRIPS_MONTH`, `UBER_TRIPS_SEASON_MONTHS`,
`UBER_TRIPS_DATA_DIR`, `UBER_TRIPS_OUT`, `UBER_TRIPS_OFFLINE`), so CI executes it end to
end on synthetic data.

## Design

```
TLC parquet ──► TripSource (Adapter) ──► CleaningPipeline ──► Analysis strategies ──► ChartRenderer / ReportWriter
                 chosen by SourceFactory     (Pipeline)          (Template Method)        (Strategy, Template Method)
                                    all wired once in app.build_study (composition root)
```

| Pattern | Where | Why |
|---|---|---|
| **Adapter** | `sources.TripSource` (`HighVolumeForHireSource`, `YellowTaxiSource`) | Each TLC dataset has its own columns and fee breakdown; analyses only see one canonical schema |
| **Factory** | `sources.SourceFactory`, `analyses.default_analyses`, `charts.default_renderers` | The CLI and the notebook pick a source by name; the report's contents are listed in one place |
| **Strategy** | `analyses.base.Analysis`, `charts.ChartRenderer`, `report.ReportWriter`, `seasonality.MonthReader`, `download.HttpClient` | Every business question, chart type, output format and data-access policy is interchangeable and testable alone |
| **Template Method** | `Analysis.run`, `TripSource.adapt`, `ChartRenderer.render`, `DocumentWriter.render`, `cleaning.FilterStep` | The invariant part (capability check and "not available" answer, schema conformance, title block, section order) is written once |
| **Pipeline** | `cleaning.CleaningPipeline`, `pipeline.StudyPipeline` | Cleaning rules and study stages run in order and account for what they did; the notebook runs stages one by one |

A question a source cannot answer is not special-cased: each analysis declares the
fields it `requires`, each source declares its `capabilities`, and `Analysis.run`
returns an explained "not available" result when they do not match.

```
src/uber_trips/
  sources.py      raw TLC layouts -> canonical schema; SourceFactory
  cleaning.py     cleaning steps and the accounting pipeline
  analyses/       one module per theme: demand, fares, geography, operations, seasonal, unsupported
  seasonality.py  month-level aggregates (download, reduce, cache)
  charts.py       matplotlib renderers (one colour system, no dual axes)
  report.py       JSON, Markdown and self-contained HTML dashboard
  pipeline.py     load -> clean -> seasonality -> analyse -> chart -> write
  app.py          composition root shared by the CLI and the notebook
  synthetic.py    TLC-shaped synthetic data for tests and CI
```

## Tests and CI

`pytest -m "not network"` runs the unit tests (every analysis against hand-built trips
with known answers, the adapters, cleaning rules, downloader with a fake HTTP client,
retries, report writers), the full study for each source on synthetic TLC-shaped files,
and the notebook top to bottom. `pytest -m network` downloads a real yellow-taxi month and
checks the numbers stay plausible (fares, R², passengers per trip, row accounting), which
guards the adapters against schema changes in new TLC releases.

GitHub Actions runs ruff, `ruff format --check` and `mypy --strict`, the test suite on
Ubuntu and Windows with Python 3.10 and 3.12, and the real-data job.

## Limitations

- One month per report, plus month-level seasonality; no forecasting.
- Driver pay per hour counts only time with a rider on board (TLC does not publish idle
  or deadheading time), so it overstates hourly income.
- Yellow-taxi tips are recorded for card payments only, and about 30% of October 2026 yellow
  records have no passenger count.
- Zone-level figures are by TLC taxi zone; "Outside of NYC" and "Unknown" have no polygon
  and are left off the maps and the zone rankings (they still count in every total and in
  the route ranking).

## License

MIT — see [LICENSE](LICENSE). The trip data belongs to the NYC Taxi & Limousine
Commission and is used under the NYC Open Data terms of use.
