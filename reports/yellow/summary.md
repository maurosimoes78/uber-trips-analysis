# NYC yellow taxi - 2026-10

4,131,198 trips analysed out of 4,366,094 records.

## Cleaning

| step | rule | rows removed |
|---|---|---:|
| derive | add duration, wait time, hour, weekday and date | 0 |
| within_period | pickup in [2026-10-01, 2026-11-01) | 35 |
| duration | 1 < duration_min <= 240 min | 93,601 |
| distance | 0 < distance_mi <= 100 mi | 125,489 |
| fare | 0 < fare <= 500 USD | 14,824 |
| plausible_speed | average speed <= 80 mph | 947 |

## Trips by hour of day

*At what time of day are there more trips?*

- **peak_hour**: 21
- **peak_trips_per_day**: 8,613
- **quietest_hour**: 4
- **quietest_trips_per_day**: 1,134

![Trips by hour of day](charts/trips_by_hour.png)

| hour | trips | trips_per_day | share |
|---|---|---|---|
| 0 | 141,598 | 4,568 | 0.0343 |
| 1 | 94,482 | 3,048 | 0.0229 |
| 2 | 64,197 | 2,071 | 0.0155 |
| 3 | 44,618 | 1,439 | 0.0108 |
| 4 | 35,168 | 1,134 | 0.00851 |
| 5 | 37,585 | 1,212 | 0.0091 |
| 6 | 71,382 | 2,303 | 0.0173 |
| 7 | 130,659 | 4,215 | 0.0316 |
| 8 | 166,674 | 5,377 | 0.0403 |
| 9 | 170,926 | 5,514 | 0.0414 |
| 10 | 171,882 | 5,545 | 0.0416 |
| 11 | 181,905 | 5,868 | 0.044 |
| 12 | 193,303 | 6,236 | 0.0468 |
| 13 | 199,544 | 6,437 | 0.0483 |
| 14 | 220,871 | 7,125 | 0.0535 |
| 15 | 233,390 | 7,529 | 0.0565 |
| 16 | 222,765 | 7,186 | 0.0539 |
| 17 | 249,301 | 8,042 | 0.0603 |
| 18 | 263,653 | 8,505 | 0.0638 |
| 19 | 254,320 | 8,204 | 0.0616 |
| 20 | 261,872 | 8,447 | 0.0634 |
| 21 | 267,003 | 8,613 | 0.0646 |
| 22 | 247,215 | 7,975 | 0.0598 |
| 23 | 206,885 | 6,674 | 0.0501 |

## Average trips by weekday and hour

*Which weekday/hour slots are the busiest?*

- **busiest_slot**: Thu 21:00
- **busiest_slot_avg_trips**: 10,333
- **busiest_weekday**: Sat
- **quietest_weekday**: Mon

![Average trips by weekday and hour](charts/weekday_hour.png)

| weekday | days | hour | trips | avg_trips | day |
|---|---|---|---|---|---|
| 0 | 4 | 0 | 8,134 | 2,034 | Mon |
| 0 | 4 | 1 | 3,795 | 949 | Mon |
| 0 | 4 | 2 | 2,163 | 541 | Mon |
| 0 | 4 | 3 | 1,602 | 400 | Mon |
| 0 | 4 | 4 | 2,607 | 652 | Mon |
| 0 | 4 | 5 | 5,032 | 1,258 | Mon |
| 0 | 4 | 6 | 10,226 | 2,556 | Mon |
| 0 | 4 | 7 | 18,009 | 4,502 | Mon |
| 0 | 4 | 8 | 22,269 | 5,567 | Mon |
| 0 | 4 | 9 | 20,648 | 5,162 | Mon |
| 0 | 4 | 10 | 19,286 | 4,822 | Mon |
| 0 | 4 | 11 | 19,828 | 4,957 | Mon |
| 0 | 4 | 12 | 20,595 | 5,149 | Mon |
| 0 | 4 | 13 | 21,281 | 5,320 | Mon |
| 0 | 4 | 14 | 25,044 | 6,261 | Mon |
| 0 | 4 | 15 | 26,340 | 6,585 | Mon |
| 0 | 4 | 16 | 24,199 | 6,050 | Mon |
| 0 | 4 | 17 | 27,014 | 6,754 | Mon |
| 0 | 4 | 18 | 27,305 | 6,826 | Mon |
| 0 | 4 | 19 | 24,957 | 6,239 | Mon |
| 0 | 4 | 20 | 27,286 | 6,822 | Mon |
| 0 | 4 | 21 | 27,730 | 6,932 | Mon |
| 0 | 4 | 22 | 21,086 | 5,272 | Mon |
| 0 | 4 | 23 | 14,591 | 3,648 | Mon |
| 1 | 4 | 0 | 7,591 | 1,898 | Tue |
| 1 | 4 | 1 | 3,456 | 864 | Tue |
| 1 | 4 | 2 | 1,820 | 455 | Tue |
| 1 | 4 | 3 | 1,285 | 321 | Tue |
| 1 | 4 | 4 | 1,777 | 444 | Tue |
| 1 | 4 | 5 | 4,283 | 1,071 | Tue |
| 1 | 4 | 6 | 9,875 | 2,469 | Tue |
| 1 | 4 | 7 | 20,456 | 5,114 | Tue |
| 1 | 4 | 8 | 25,727 | 6,432 | Tue |
| 1 | 4 | 9 | 24,655 | 6,164 | Tue |
| 1 | 4 | 10 | 22,308 | 5,577 | Tue |
| 1 | 4 | 11 | 22,377 | 5,594 | Tue |
| 1 | 4 | 12 | 23,117 | 5,779 | Tue |
| 1 | 4 | 13 | 23,406 | 5,852 | Tue |
| 1 | 4 | 14 | 26,367 | 6,592 | Tue |
| 1 | 4 | 15 | 28,497 | 7,124 | Tue |
| 1 | 4 | 16 | 26,416 | 6,604 | Tue |
| 1 | 4 | 17 | 31,435 | 7,859 | Tue |
| 1 | 4 | 18 | 32,491 | 8,123 | Tue |
| 1 | 4 | 19 | 31,048 | 7,762 | Tue |
| 1 | 4 | 20 | 35,220 | 8,805 | Tue |
| 1 | 4 | 21 | 36,529 | 9,132 | Tue |
| 1 | 4 | 22 | 30,928 | 7,732 | Tue |
| 1 | 4 | 23 | 19,047 | 4,762 | Tue |
| 2 | 4 | 0 | 9,177 | 2,294 | Wed |
| 2 | 4 | 1 | 4,448 | 1,112 | Wed |
| 2 | 4 | 2 | 2,388 | 597 | Wed |
| 2 | 4 | 3 | 1,588 | 397 | Wed |
| 2 | 4 | 4 | 1,884 | 471 | Wed |
| 2 | 4 | 5 | 4,335 | 1,084 | Wed |
| 2 | 4 | 6 | 9,957 | 2,489 | Wed |
| 2 | 4 | 7 | 21,700 | 5,425 | Wed |
| 2 | 4 | 8 | 27,274 | 6,818 | Wed |
| 2 | 4 | 9 | 25,024 | 6,256 | Wed |
| 2 | 4 | 10 | 22,987 | 5,747 | Wed |
| 2 | 4 | 11 | 23,714 | 5,928 | Wed |
| 2 | 4 | 12 | 25,318 | 6,330 | Wed |
| 2 | 4 | 13 | 25,166 | 6,292 | Wed |
| 2 | 4 | 14 | 27,616 | 6,904 | Wed |
| 2 | 4 | 15 | 29,258 | 7,314 | Wed |
| 2 | 4 | 16 | 27,210 | 6,802 | Wed |
| 2 | 4 | 17 | 31,834 | 7,958 | Wed |
| 2 | 4 | 18 | 33,951 | 8,488 | Wed |
| 2 | 4 | 19 | 33,341 | 8,335 | Wed |
| 2 | 4 | 20 | 37,322 | 9,330 | Wed |
| 2 | 4 | 21 | 38,979 | 9,745 | Wed |
| 2 | 4 | 22 | 33,214 | 8,304 | Wed |
| 2 | 4 | 23 | 23,371 | 5,843 | Wed |
| 3 | 5 | 0 | 14,999 | 3,000 | Thu |
| 3 | 5 | 1 | 7,493 | 1,499 | Thu |
| 3 | 5 | 2 | 3,937 | 787 | Thu |
| 3 | 5 | 3 | 2,633 | 527 | Thu |
| 3 | 5 | 4 | 3,103 | 621 | Thu |
| 3 | 5 | 5 | 6,183 | 1,237 | Thu |
| 3 | 5 | 6 | 13,664 | 2,733 | Thu |
| 3 | 5 | 7 | 27,303 | 5,461 | Thu |
| 3 | 5 | 8 | 34,437 | 6,887 | Thu |
| 3 | 5 | 9 | 32,400 | 6,480 | Thu |
| 3 | 5 | 10 | 29,160 | 5,832 | Thu |
| 3 | 5 | 11 | 29,869 | 5,974 | Thu |
| 3 | 5 | 12 | 30,587 | 6,117 | Thu |
| 3 | 5 | 13 | 31,519 | 6,304 | Thu |
| 3 | 5 | 14 | 36,421 | 7,284 | Thu |
| 3 | 5 | 15 | 38,991 | 7,798 | Thu |
| 3 | 5 | 16 | 35,730 | 7,146 | Thu |
| 3 | 5 | 17 | 41,676 | 8,335 | Thu |
| 3 | 5 | 18 | 45,304 | 9,061 | Thu |
| 3 | 5 | 19 | 44,164 | 8,833 | Thu |
| 3 | 5 | 20 | 49,143 | 9,829 | Thu |
| 3 | 5 | 21 | 51,667 | 10,333 | Thu |
| 3 | 5 | 22 | 49,035 | 9,807 | Thu |
| 3 | 5 | 23 | 38,456 | 7,691 | Thu |
| 4 | 5 | 0 | 24,397 | 4,879 | Fri |
| 4 | 5 | 1 | 14,035 | 2,807 | Fri |
| 4 | 5 | 2 | 8,379 | 1,676 | Fri |
| 4 | 5 | 3 | 5,263 | 1,053 | Fri |
| 4 | 5 | 4 | 4,728 | 946 | Fri |
| 4 | 5 | 5 | 6,690 | 1,338 | Fri |
| 4 | 5 | 6 | 13,435 | 2,687 | Fri |
| 4 | 5 | 7 | 24,458 | 4,892 | Fri |
| 4 | 5 | 8 | 29,357 | 5,871 | Fri |
| 4 | 5 | 9 | 27,810 | 5,562 | Fri |
| 4 | 5 | 10 | 27,581 | 5,516 | Fri |
| 4 | 5 | 11 | 28,207 | 5,641 | Fri |
| 4 | 5 | 12 | 29,763 | 5,953 | Fri |
| 4 | 5 | 13 | 31,788 | 6,358 | Fri |
| 4 | 5 | 14 | 37,858 | 7,572 | Fri |
| 4 | 5 | 15 | 40,094 | 8,019 | Fri |
| 4 | 5 | 16 | 34,951 | 6,990 | Fri |
| 4 | 5 | 17 | 40,079 | 8,016 | Fri |
| 4 | 5 | 18 | 44,074 | 8,815 | Fri |
| 4 | 5 | 19 | 44,571 | 8,914 | Fri |
| 4 | 5 | 20 | 44,086 | 8,817 | Fri |
| 4 | 5 | 21 | 44,426 | 8,885 | Fri |
| 4 | 5 | 22 | 46,784 | 9,357 | Fri |
| 4 | 5 | 23 | 47,184 | 9,437 | Fri |
| 5 | 5 | 0 | 41,763 | 8,353 | Sat |
| 5 | 5 | 1 | 33,783 | 6,757 | Sat |
| 5 | 5 | 2 | 25,200 | 5,040 | Sat |
| 5 | 5 | 3 | 17,852 | 3,570 | Sat |
| 5 | 5 | 4 | 11,370 | 2,274 | Sat |
| 5 | 5 | 5 | 5,771 | 1,154 | Sat |
| 5 | 5 | 6 | 7,634 | 1,527 | Sat |
| 5 | 5 | 7 | 10,792 | 2,158 | Sat |
| 5 | 5 | 8 | 16,423 | 3,285 | Sat |
| 5 | 5 | 9 | 22,954 | 4,591 | Sat |
| 5 | 5 | 10 | 27,657 | 5,531 | Sat |
| 5 | 5 | 11 | 30,981 | 6,196 | Sat |
| 5 | 5 | 12 | 34,620 | 6,924 | Sat |
| 5 | 5 | 13 | 35,845 | 7,169 | Sat |
| 5 | 5 | 14 | 36,943 | 7,389 | Sat |
| 5 | 5 | 15 | 39,590 | 7,918 | Sat |
| 5 | 5 | 16 | 42,383 | 8,477 | Sat |
| 5 | 5 | 17 | 44,717 | 8,943 | Sat |
| 5 | 5 | 18 | 48,547 | 9,709 | Sat |
| 5 | 5 | 19 | 49,187 | 9,837 | Sat |
| 5 | 5 | 20 | 44,144 | 8,829 | Sat |
| 5 | 5 | 21 | 44,563 | 8,913 | Sat |
| 5 | 5 | 22 | 47,552 | 9,510 | Sat |
| 5 | 5 | 23 | 50,735 | 10,147 | Sat |
| 6 | 4 | 0 | 35,537 | 8,884 | Sun |
| 6 | 4 | 1 | 27,472 | 6,868 | Sun |
| 6 | 4 | 2 | 20,310 | 5,078 | Sun |
| 6 | 4 | 3 | 14,395 | 3,599 | Sun |
| 6 | 4 | 4 | 9,699 | 2,425 | Sun |
| 6 | 4 | 5 | 5,291 | 1,323 | Sun |
| 6 | 4 | 6 | 6,591 | 1,648 | Sun |
| 6 | 4 | 7 | 7,941 | 1,985 | Sun |
| 6 | 4 | 8 | 11,187 | 2,797 | Sun |
| 6 | 4 | 9 | 17,435 | 4,359 | Sun |
| 6 | 4 | 10 | 22,903 | 5,726 | Sun |
| 6 | 4 | 11 | 26,929 | 6,732 | Sun |
| 6 | 4 | 12 | 29,303 | 7,326 | Sun |
| 6 | 4 | 13 | 30,539 | 7,635 | Sun |
| 6 | 4 | 14 | 30,622 | 7,656 | Sun |
| 6 | 4 | 15 | 30,620 | 7,655 | Sun |
| 6 | 4 | 16 | 31,876 | 7,969 | Sun |
| 6 | 4 | 17 | 32,546 | 8,136 | Sun |
| 6 | 4 | 18 | 31,981 | 7,995 | Sun |
| 6 | 4 | 19 | 27,052 | 6,763 | Sun |
| 6 | 4 | 20 | 24,671 | 6,168 | Sun |
| 6 | 4 | 21 | 23,109 | 5,777 | Sun |
| 6 | 4 | 22 | 18,616 | 4,654 | Sun |
| 6 | 4 | 23 | 13,501 | 3,375 | Sun |

## Trips per day

*How does demand move across the days of the month?*

- **mean_daily_trips**: 133,264
- **busiest_day**: 2026-10-31
- **busiest_day_trips**: 163,612
- **quietest_day**: 2026-10-12
- **quietest_day_trips**: 93,925

![Trips per day](charts/daily_trips.png)

| date | trips | fare_revenue | weekday | day |
|---|---|---|---|---|
| 2026-10-01 | 136,307 | 3,109,962 | 3 | Thu |
| 2026-10-02 | 137,333 | 3,038,609 | 4 | Fri |
| 2026-10-03 | 149,523 | 3,410,203 | 5 | Sat |
| 2026-10-04 | 128,300 | 3,097,610 | 6 | Sun |
| 2026-10-05 | 106,923 | 2,400,945 | 0 | Mon |
| 2026-10-06 | 121,919 | 2,680,104 | 1 | Tue |
| 2026-10-07 | 126,829 | 2,836,042 | 2 | Wed |
| 2026-10-08 | 136,599 | 3,183,906 | 3 | Thu |
| 2026-10-09 | 133,168 | 3,041,632 | 4 | Fri |
| 2026-10-10 | 145,048 | 3,328,816 | 5 | Sat |
| 2026-10-11 | 136,029 | 3,250,111 | 6 | Sun |
| 2026-10-12 | 93,925 | 2,187,690 | 0 | Mon |
| 2026-10-13 | 119,037 | 2,719,793 | 1 | Tue |
| 2026-10-14 | 128,877 | 2,859,218 | 2 | Wed |
| 2026-10-15 | 139,367 | 3,270,975 | 3 | Thu |
| 2026-10-16 | 138,877 | 3,125,384 | 4 | Fri |
| 2026-10-17 | 157,067 | 3,497,160 | 5 | Sat |
| 2026-10-18 | 135,900 | 3,146,834 | 6 | Sun |
| 2026-10-19 | 111,832 | 2,505,503 | 0 | Mon |
| 2026-10-20 | 125,048 | 2,802,210 | 1 | Tue |
| 2026-10-21 | 134,263 | 3,000,368 | 2 | Wed |
| 2026-10-22 | 143,514 | 3,285,430 | 3 | Thu |
| 2026-10-23 | 141,417 | 3,153,367 | 4 | Fri |
| 2026-10-24 | 155,756 | 3,541,316 | 5 | Sat |
| 2026-10-25 | 129,897 | 2,994,356 | 6 | Sun |
| 2026-10-26 | 108,347 | 2,382,213 | 0 | Mon |
| 2026-10-27 | 124,107 | 2,742,192 | 1 | Tue |
| 2026-10-28 | 131,087 | 2,919,838 | 2 | Wed |
| 2026-10-29 | 142,087 | 3,278,528 | 3 | Thu |
| 2026-10-30 | 149,203 | 3,411,703 | 4 | Fri |
| 2026-10-31 | 163,612 | 4,013,928 | 5 | Sat |

## Passengers per trip

*How many passengers ride, and how many per trip?*

- **passengers_total**: 3,580,241
- **passengers_per_trip**: 1.23
- **solo_share**: 0.835
- **peak_passenger_hour**: 18
- **trips_with_count**: 0.704

![Passengers per trip](charts/passengers.png)

| hour | passengers | passengers_per_trip | passengers_per_day |
|---|---|---|---|
| 0 | 95,271 | 1.26 | 3,073 |
| 1 | 59,620 | 1.27 | 1,923 |
| 2 | 38,046 | 1.27 | 1,227 |
| 3 | 24,982 | 1.26 | 806 |
| 4 | 16,329 | 1.23 | 527 |
| 5 | 18,580 | 1.14 | 599 |
| 6 | 38,517 | 1.1 | 1,242 |
| 7 | 84,987 | 1.12 | 2,742 |
| 8 | 117,674 | 1.13 | 3,796 |
| 9 | 138,930 | 1.15 | 4,482 |
| 10 | 156,872 | 1.19 | 5,060 |
| 11 | 172,383 | 1.2 | 5,561 |
| 12 | 184,728 | 1.21 | 5,959 |
| 13 | 192,395 | 1.22 | 6,206 |
| 14 | 216,799 | 1.24 | 6,994 |
| 15 | 231,111 | 1.25 | 7,455 |
| 16 | 236,880 | 1.25 | 7,641 |
| 17 | 259,290 | 1.25 | 8,364 |
| 18 | 263,005 | 1.23 | 8,484 |
| 19 | 239,552 | 1.25 | 7,727 |
| 20 | 221,446 | 1.26 | 7,143 |
| 21 | 226,233 | 1.27 | 7,298 |
| 22 | 196,708 | 1.28 | 6,345 |
| 23 | 149,903 | 1.27 | 4,836 |

## Fare summary

*What is the average cost of a trip?*

- **trips**: 4,131,198
- **fare_mean**: 22.8
- **fare_median**: 17.4
- **fare_p10**: 7.9
- **fare_p90**: 44.7
- **total_mean**: 32
- **tip_mean**: 2.87
- **tipped_share**: 0.59
- **tip_rate**: 0.126
- **fare_per_mile**: 6.24
- **fare_per_minute**: 1.21
- **distance_mean_mi**: 3.65
- **duration_mean_min**: 18.9

> Fare is the metered fare before surcharges; tips are recorded for card payments only.

| trips | fare_mean | fare_median | fare_p10 | fare_p90 | total_mean | tip_mean | tipped_share | tip_rate | fare_per_mile | fare_per_minute | distance_mean_mi | duration_mean_min |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4,131,198 | 22.8 | 17.4 | 7.9 | 44.7 | 32 | 2.87 | 0.59 | 0.126 | 6.24 | 1.21 | 3.65 | 18.9 |

## Fare distribution

*How are fares distributed?*

- **modal_bin**: $10-12
- **share_above_upper**: 0.0017
- **upper_usd**: 120

![Fare distribution](charts/fare_distribution.png)

| bin_start | trips | share |
|---|---|---|
| 0 | 361 | 8.74e-05 |
| 2 | 11,273 | 0.00273 |
| 4 | 159,897 | 0.0387 |
| 6 | 349,129 | 0.0845 |
| 8 | 274,997 | 0.0666 |
| 10 | 395,011 | 0.0956 |
| 12 | 363,890 | 0.0881 |
| 14 | 319,996 | 0.0775 |
| 16 | 269,615 | 0.0653 |
| 18 | 233,208 | 0.0565 |
| 20 | 202,858 | 0.0491 |
| 22 | 149,769 | 0.0363 |
| 24 | 167,583 | 0.0406 |
| 26 | 137,853 | 0.0334 |
| 28 | 124,591 | 0.0302 |
| 30 | 111,381 | 0.027 |
| 32 | 98,021 | 0.0237 |
| 34 | 89,783 | 0.0217 |
| 36 | 63,135 | 0.0153 |
| 38 | 65,805 | 0.0159 |
| 40 | 59,357 | 0.0144 |
| 42 | 52,264 | 0.0127 |
| 44 | 48,518 | 0.0117 |
| 46 | 36,281 | 0.00878 |
| 48 | 31,934 | 0.00773 |
| 50 | 24,515 | 0.00593 |
| 52 | 24,223 | 0.00586 |
| 54 | 21,603 | 0.00523 |
| 56 | 17,236 | 0.00417 |
| 58 | 14,789 | 0.00358 |
| 60 | 13,393 | 0.00324 |
| 62 | 10,975 | 0.00266 |
| 64 | 9,938 | 0.00241 |
| 66 | 8,439 | 0.00204 |
| 68 | 7,140 | 0.00173 |
| 70 | 103,047 | 0.0249 |
| 72 | 5,536 | 0.00134 |
| 74 | 5,032 | 0.00122 |
| 76 | 4,093 | 0.000991 |
| 78 | 3,036 | 0.000735 |
| 80 | 3,694 | 0.000894 |
| 82 | 3,081 | 0.000746 |
| 84 | 4,399 | 0.00106 |
| 86 | 3,432 | 0.000831 |
| 88 | 2,833 | 0.000686 |
| 90 | 2,337 | 0.000566 |
| 92 | 1,602 | 0.000388 |
| 94 | 2,103 | 0.000509 |
| 96 | 1,952 | 0.000473 |
| 98 | 1,441 | 0.000349 |
| 100 | 1,709 | 0.000414 |
| 102 | 1,031 | 0.00025 |
| 104 | 1,045 | 0.000253 |
| 106 | 758 | 0.000183 |
| 108 | 635 | 0.000154 |
| 110 | 786 | 0.00019 |
| 112 | 440 | 0.000107 |
| 114 | 540 | 0.000131 |
| 116 | 449 | 0.000109 |
| 118 | 7,426 | 0.0018 |

## Fare by trip distance

*How does the fare grow with trip distance (mi)?*

- **pearson_r**: 0.879
- **share_outside_bins**: 0.001

![Fare by trip distance](charts/fare_by_distance.png)

| trips | measure_median | fare_p25 | fare_median | fare_p75 | lo | hi |
|---|---|---|---|---|---|---|
| 790,074 | 0.7 | 6.5 | 7.9 | 10 | 0 | 1 |
| 1,210,440 | 1.42 | 10.1 | 12.8 | 15.6 | 1 | 2 |
| 649,076 | 2.4 | 15.6 | 18.4 | 22.6 | 2 | 3 |
| 359,573 | 3.42 | 19.8 | 23.2 | 28.2 | 3 | 4 |
| 236,333 | 4.44 | 23.3 | 26.9 | 32.2 | 4 | 5 |
| 169,658 | 5.44 | 26.1 | 30.3 | 35.5 | 5 | 6 |
| 225,476 | 6.86 | 30.2 | 34.2 | 40.2 | 6 | 8 |
| 170,340 | 8.92 | 36.4 | 40.8 | 46.7 | 8 | 10 |
| 100,494 | 10.8 | 42.9 | 47.4 | 53.4 | 10 | 12 |
| 59,392 | 13.2 | 50 | 56.7 | 64.7 | 12 | 15 |
| 126,577 | 17.4 | 70 | 70 | 70 | 15 | 20 |
| 22,028 | 21.1 | 70 | 70 | 87.7 | 20 | 25 |
| 7,623 | 27 | 70 | 96.8 | 107 | 25 | 30 |

## Fare by trip duration

*How does the fare grow with trip duration (min)?*

- **pearson_r**: 0.832
- **share_outside_bins**: 0.0015

![Fare by trip duration](charts/fare_by_duration.png)

| trips | measure_median | fare_p25 | fare_median | fare_p75 | lo | hi |
|---|---|---|---|---|---|---|
| 265,038 | 3.83 | 5.1 | 5.8 | 6.5 | 0 | 5 |
| 822,402 | 7.65 | 7.9 | 9.3 | 10 | 5 | 10 |
| 854,314 | 12.4 | 12.1 | 13.5 | 15.7 | 10 | 15 |
| 696,424 | 17.3 | 15.7 | 18.2 | 23.3 | 15 | 20 |
| 507,315 | 22.3 | 20.2 | 24 | 31 | 20 | 25 |
| 341,294 | 27.2 | 24.7 | 29.7 | 37.3 | 25 | 30 |
| 358,798 | 33.9 | 30.9 | 38 | 47.1 | 30 | 40 |
| 149,581 | 44 | 41.5 | 50.6 | 68.1 | 40 | 50 |
| 70,495 | 54.1 | 53.4 | 67 | 70 | 50 | 60 |
| 45,121 | 65.5 | 67.4 | 70 | 70.2 | 60 | 75 |
| 14,381 | 80.3 | 70 | 70 | 80 | 75 | 90 |

## Linear fare model

*How much does each extra mile and minute add to the fare?*

- **base_usd**: 4.06
- **per_mile_usd**: 2.44
- **per_minute_usd**: 0.52
- **r_squared**: 0.837

| term | coefficient |
|---|---|
| base | 4.06 |
| per_mile | 2.44 |
| per_minute | 0.52 |

## Origin-destination share by borough

*Between which boroughs do people travel?*

- **intra_borough_share**: 0.826
- **outside_or_unknown_share**: 0.006
- **top_flow**: Manhattan -> Manhattan
- **top_flow_share**: 0.797

![Origin-destination share by borough](charts/borough_flows.png)

| pu_borough | do_borough | trips | share |
|---|---|---|---|
| Manhattan | Manhattan | 3,294,299 | 0.797 |
| Queens | Manhattan | 206,980 | 0.0501 |
| Manhattan | Brooklyn | 148,055 | 0.0358 |
| Manhattan | Queens | 133,852 | 0.0324 |
| Brooklyn | Manhattan | 79,280 | 0.0192 |
| Queens | Queens | 69,345 | 0.0168 |
| Queens | Brooklyn | 49,742 | 0.012 |
| Brooklyn | Brooklyn | 43,112 | 0.0104 |
| Manhattan | Bronx | 29,455 | 0.00713 |
| Brooklyn | Queens | 13,122 | 0.00318 |
| Bronx | Manhattan | 12,045 | 0.00292 |
| Manhattan | N/A | 8,929 | 0.00216 |
| Queens | N/A | 8,732 | 0.00211 |
| Bronx | Bronx | 7,232 | 0.00175 |
| Manhattan | EWR | 7,110 | 0.00172 |
| Queens | Bronx | 5,569 | 0.00135 |
| Manhattan | Unknown | 2,679 | 0.000648 |
| Unknown | Manhattan | 1,816 | 0.00044 |
| Brooklyn | Bronx | 1,808 | 0.000438 |
| Unknown | Unknown | 1,350 | 0.000327 |
| Bronx | Queens | 1,123 | 0.000272 |
| Bronx | Brooklyn | 1,118 | 0.000271 |
| Manhattan | Staten Island | 1,113 | 0.000269 |
| Queens | Staten Island | 420 | 0.000102 |
| Brooklyn | N/A | 400 | 9.68e-05 |
| Brooklyn | Staten Island | 283 | 6.85e-05 |
| N/A | N/A | 220 | 5.33e-05 |
| Staten Island | Brooklyn | 220 | 5.33e-05 |
| Bronx | N/A | 218 | 5.28e-05 |
| Queens | EWR | 190 | 4.6e-05 |
| Unknown | Queens | 176 | 4.26e-05 |
| Staten Island | Staten Island | 174 | 4.21e-05 |
| N/A | EWR | 165 | 3.99e-05 |
| Unknown | Brooklyn | 147 | 3.56e-05 |
| Queens | Unknown | 120 | 2.9e-05 |
| Brooklyn | EWR | 111 | 2.69e-05 |
| Staten Island | Manhattan | 110 | 2.66e-05 |
| N/A | Queens | 93 | 2.25e-05 |
| N/A | Manhattan | 90 | 2.18e-05 |
| Unknown | N/A | 28 | 6.78e-06 |
| Staten Island | Queens | 27 | 6.54e-06 |
| Unknown | EWR | 20 | 4.84e-06 |
| Unknown | Bronx | 19 | 4.6e-06 |
| Bronx | Staten Island | 18 | 4.36e-06 |
| N/A | Brooklyn | 13 | 3.15e-06 |
| EWR | EWR | 12 | 2.9e-06 |
| N/A | Bronx | 11 | 2.66e-06 |
| EWR | Manhattan | 9 | 2.18e-06 |
| Brooklyn | Unknown | 9 | 2.18e-06 |
| Staten Island | EWR | 7 | 1.69e-06 |
| Bronx | EWR | 6 | 1.45e-06 |
| Staten Island | N/A | 5 | 1.21e-06 |
| Staten Island | Bronx | 4 | 9.68e-07 |
| Unknown | Staten Island | 3 | 7.26e-07 |
| EWR | N/A | 3 | 7.26e-07 |
| EWR | Brooklyn | 1 | 2.42e-07 |

## Pickups and drop-offs by taxi zone

*Which zones generate and attract the most trips?*

- **top_pickup_zone**: Upper East Side South (Manhattan)
- **top_pickup_trips**: 194,034
- **top_dropoff_zone**: Upper East Side North (Manhattan)
- **top_dropoff_trips**: 174,996
- **dropoffs_outside_or_unknown_share**: 0.0055

![Pickups and drop-offs by taxi zone](charts/zone_activity.png)

| zone_id | borough | zone | pickups | dropoffs | net_inflow |
|---|---|---|---|---|---|
| 237 | Manhattan | Upper East Side South | 194,034 | 172,711 | -21,323 |
| 236 | Manhattan | Upper East Side North | 172,201 | 174,996 | 2,795 |
| 161 | Manhattan | Midtown Center | 164,379 | 136,605 | -27,774 |
| 132 | Queens | JFK Airport | 144,924 | 31,341 | -113,583 |
| 142 | Manhattan | Lincoln Square East | 129,620 | 111,397 | -18,223 |
| 162 | Manhattan | Midtown East | 122,164 | 107,476 | -14,688 |
| 79 | Manhattan | East Village | 116,751 | 95,746 | -21,005 |
| 186 | Manhattan | Penn Station/Madison Sq West | 116,210 | 78,807 | -37,403 |
| 138 | Queens | LaGuardia Airport | 112,756 | 42,126 | -70,630 |
| 230 | Manhattan | Times Sq/Theatre District | 110,830 | 107,572 | -3,258 |
| 239 | Manhattan | Upper West Side South | 108,286 | 107,359 | -927 |
| 234 | Manhattan | Union Sq | 106,371 | 93,263 | -13,108 |
| 68 | Manhattan | East Chelsea | 105,794 | 101,687 | -4,107 |
| 170 | Manhattan | Murray Hill | 104,880 | 107,060 | 2,180 |
| 163 | Manhattan | Midtown North | 104,371 | 92,784 | -11,587 |
| 141 | Manhattan | Lenox Hill West | 94,520 | 102,430 | 7,910 |
| 48 | Manhattan | Clinton East | 93,701 | 88,272 | -5,429 |
| 249 | Manhattan | West Village | 90,749 | 72,438 | -18,311 |
| 140 | Manhattan | Lenox Hill East | 83,636 | 83,440 | -196 |
| 263 | Manhattan | Yorkville West | 80,626 | 83,999 | 3,373 |
| 164 | Manhattan | Midtown South | 80,427 | 77,810 | -2,617 |
| 238 | Manhattan | Upper West Side North | 79,907 | 89,481 | 9,574 |
| 107 | Manhattan | Gramercy | 78,791 | 73,674 | -5,117 |
| 246 | Manhattan | West Chelsea/Hudson Yards | 77,616 | 87,643 | 10,027 |
| 229 | Manhattan | Sutton Place/Turtle Bay North | 68,292 | 79,523 | 11,231 |
| 90 | Manhattan | Flatiron | 62,914 | 56,724 | -6,190 |
| 262 | Manhattan | Yorkville East | 62,566 | 63,646 | 1,080 |
| 231 | Manhattan | TriBeCa/Civic Center | 59,852 | 69,760 | 9,908 |
| 148 | Manhattan | Lower East Side | 58,998 | 53,186 | -5,812 |
| 114 | Manhattan | Greenwich Village South | 58,444 | 43,302 | -15,142 |
| 113 | Manhattan | Greenwich Village North | 57,499 | 50,681 | -6,818 |
| 43 | Manhattan | Central Park | 51,771 | 39,774 | -11,997 |
| 100 | Manhattan | Garment District | 50,714 | 43,284 | -7,430 |
| 143 | Manhattan | Lincoln Square West | 50,535 | 58,548 | 8,013 |
| 137 | Manhattan | Kips Bay | 47,466 | 53,686 | 6,220 |
| 144 | Manhattan | Little Italy/NoLiTa | 44,148 | 41,452 | -2,696 |
| 233 | Manhattan | UN/Turtle Bay South | 43,814 | 57,099 | 13,285 |
| 158 | Manhattan | Meatpacking/West Village West | 42,658 | 43,520 | 862 |
| 87 | Manhattan | Financial District North | 34,249 | 43,275 | 9,026 |
| 211 | Manhattan | SoHo | 33,792 | 36,683 | 2,891 |
| 151 | Manhattan | Manhattan Valley | 33,712 | 35,920 | 2,208 |
| 50 | Manhattan | Clinton West | 32,290 | 44,306 | 12,016 |
| 75 | Manhattan | East Harlem South | 31,504 | 46,749 | 15,245 |
| 166 | Manhattan | Morningside Heights | 31,422 | 33,877 | 2,455 |
| 13 | Manhattan | Battery Park City | 26,944 | 32,737 | 5,793 |
| 125 | Manhattan | Hudson Sq | 20,295 | 22,207 | 1,912 |
| 261 | Manhattan | World Trade Center | 20,228 | 22,022 | 1,794 |
| 4 | Manhattan | Alphabet City | 19,397 | 22,297 | 2,900 |
| 41 | Manhattan | Central Harlem | 18,629 | 25,840 | 7,211 |
| 74 | Manhattan | East Harlem North | 16,881 | 29,703 | 12,822 |
| 88 | Manhattan | Financial District South | 16,837 | 22,212 | 5,375 |
| 232 | Manhattan | Two Bridges/Seward Park | 14,670 | 24,522 | 9,852 |
| 24 | Manhattan | Bloomingdale | 14,144 | 14,640 | 496 |
| 255 | Brooklyn | Williamsburg (North Side) | 13,444 | 16,359 | 2,915 |
| 42 | Manhattan | Central Harlem North | 13,246 | 20,094 | 6,848 |
| 224 | Manhattan | Stuy Town/Peter Cooper Village | 12,103 | 17,833 | 5,730 |
| 244 | Manhattan | Washington Heights South | 11,726 | 22,496 | 10,770 |
| 45 | Manhattan | Chinatown | 10,604 | 13,732 | 3,128 |
| 209 | Manhattan | Seaport | 10,493 | 13,654 | 3,161 |
| 116 | Manhattan | Hamilton Heights | 10,135 | 14,609 | 4,474 |
| 7 | Queens | Astoria | 9,526 | 15,109 | 5,583 |
| 256 | Brooklyn | Williamsburg (South Side) | 9,273 | 13,755 | 4,482 |
| 145 | Queens | Long Island City/Hunters Point | 9,210 | 14,011 | 4,801 |
| 70 | Queens | East Elmhurst | 8,687 | 2,037 | -6,650 |
| 112 | Brooklyn | Greenpoint | 8,459 | 17,006 | 8,547 |
| 80 | Brooklyn | East Williamsburg | 7,937 | 10,358 | 2,421 |
| 226 | Queens | Sunnyside | 7,386 | 8,195 | 809 |
| 37 | Brooklyn | Bushwick South | 7,135 | 11,275 | 4,140 |
| 152 | Manhattan | Manhattanville | 6,689 | 8,342 | 1,653 |
| 97 | Brooklyn | Fort Greene | 6,522 | 7,854 | 1,332 |
| 33 | Brooklyn | Brooklyn Heights | 5,923 | 11,157 | 5,234 |
| 65 | Brooklyn | Downtown Brooklyn/MetroTech | 5,834 | 7,685 | 1,851 |
| 25 | Brooklyn | Boerum Hill | 5,560 | 8,288 | 2,728 |
| 66 | Brooklyn | DUMBO/Vinegar Hill | 5,386 | 6,829 | 1,443 |
| 243 | Manhattan | Washington Heights North | 5,234 | 13,343 | 8,109 |
| 181 | Brooklyn | Park Slope | 5,098 | 12,715 | 7,617 |
| 146 | Queens | Long Island City/Queens Plaza | 5,088 | 4,871 | -217 |
| 61 | Brooklyn | Crown Heights North | 5,034 | 9,967 | 4,933 |
| 36 | Brooklyn | Bushwick North | 4,625 | 7,492 | 2,867 |
| 49 | Brooklyn | Clinton Hill | 4,150 | 8,163 | 4,013 |
| 179 | Queens | Old Astoria | 3,902 | 5,986 | 2,084 |
| 17 | Brooklyn | Bedford | 3,690 | 7,423 | 3,733 |
| 225 | Brooklyn | Stuyvesant Heights | 3,684 | 7,327 | 3,643 |
| 264 | Unknown | N/A | 3,559 | 4,158 | 599 |
| 129 | Queens | Jackson Heights | 3,405 | 6,043 | 2,638 |
| 223 | Queens | Steinway | 3,335 | 7,110 | 3,775 |
| 168 | Bronx | Mott Haven/Port Morris | 3,018 | 4,076 | 1,058 |
| 260 | Queens | Woodside | 2,658 | 3,584 | 926 |
| 193 | Queens | Queensbridge/Ravenswood | 2,567 | 3,419 | 852 |
| 40 | Brooklyn | Carroll Gardens | 2,394 | 4,752 | 2,358 |
| 188 | Brooklyn | Prospect-Lefferts Gardens | 2,380 | 4,998 | 2,618 |
| 127 | Manhattan | Inwood | 2,359 | 6,268 | 3,909 |
| 89 | Brooklyn | Flatbush/Ditmas Park | 2,293 | 5,094 | 2,801 |
| 228 | Brooklyn | Sunset Park West | 2,204 | 4,063 | 1,859 |
| 189 | Brooklyn | Prospect Heights | 2,140 | 4,662 | 2,522 |
| 157 | Queens | Maspeth | 2,074 | 2,760 | 686 |
| 198 | Queens | Ridgewood | 2,027 | 5,336 | 3,309 |
| 130 | Queens | Jamaica | 1,981 | 3,071 | 1,090 |
| 52 | Brooklyn | Cobble Hill | 1,965 | 3,145 | 1,180 |
| 95 | Queens | Forest Hills | 1,896 | 6,421 | 4,525 |
| 195 | Brooklyn | Red Hook | 1,834 | 2,891 | 1,057 |
| 82 | Queens | Elmhurst | 1,709 | 3,930 | 2,221 |
| 106 | Brooklyn | Gowanus | 1,505 | 2,536 | 1,031 |
| 76 | Brooklyn | East New York | 1,495 | 3,029 | 1,534 |
| 247 | Bronx | West Concourse | 1,478 | 1,920 | 442 |
| 177 | Brooklyn | Ocean Hill | 1,464 | 1,915 | 451 |
| 62 | Brooklyn | Crown Heights South | 1,269 | 2,787 | 1,518 |
| 39 | Brooklyn | Canarsie | 1,226 | 2,120 | 894 |
| 216 | Queens | South Ozone Park | 1,201 | 3,350 | 2,149 |
| 34 | Brooklyn | Brooklyn Navy Yard | 1,195 | 1,634 | 439 |
| 14 | Brooklyn | Bay Ridge | 1,088 | 3,868 | 2,780 |
| 12 | Manhattan | Battery Park | 1,071 | 1,729 | 658 |
| 92 | Queens | Flushing | 1,051 | 3,319 | 2,268 |
| 159 | Bronx | Melrose South | 1,022 | 1,765 | 743 |
| 10 | Queens | Baisley Park | 988 | 3,006 | 2,018 |
| 197 | Queens | Richmond Hill | 969 | 1,687 | 718 |
| 69 | Bronx | East Concourse/Concourse Village | 946 | 1,952 | 1,006 |
| 83 | Queens | Elmhurst/Maspeth | 893 | 1,702 | 809 |
| 35 | Brooklyn | Brownsville | 878 | 1,326 | 448 |
| 85 | Brooklyn | Erasmus | 858 | 1,778 | 920 |
| 72 | Brooklyn | East Flatbush/Remsen Village | 857 | 1,391 | 534 |
| 71 | Brooklyn | East Flatbush/Farragut | 824 | 1,450 | 626 |
| 220 | Bronx | Spuyten Duyvil/Kingsbridge | 817 | 2,421 | 1,604 |
| 213 | Bronx | Soundview/Castle Hill | 805 | 1,394 | 589 |
| 133 | Brooklyn | Kensington | 762 | 1,564 | 802 |
| 196 | Queens | Rego Park | 761 | 1,862 | 1,101 |
| 56 | Queens | Corona | 759 | 1,908 | 1,149 |
| 91 | Brooklyn | Flatlands | 742 | 1,349 | 607 |
| 93 | Queens | Flushing Meadows-Corona Park | 702 | 2,981 | 2,279 |
| 119 | Bronx | Highbridge | 690 | 1,118 | 428 |
| 235 | Bronx | University Heights/Morris Heights | 689 | 1,302 | 613 |
| 63 | Brooklyn | Cypress Hills | 684 | 1,180 | 496 |
| 215 | Queens | South Jamaica | 680 | 1,040 | 360 |
| 28 | Queens | Briarwood/Jamaica Hills | 658 | 1,841 | 1,183 |
| 54 | Brooklyn | Columbia Street | 654 | 1,165 | 511 |
| 134 | Queens | Kew Gardens | 650 | 1,470 | 820 |
| 257 | Brooklyn | Windsor Terrace | 633 | 2,374 | 1,741 |
| 167 | Bronx | Morrisania/Melrose | 621 | 1,143 | 522 |
| 212 | Bronx | Soundview/Bruckner | 620 | 775 | 155 |
| 169 | Bronx | Mount Hope | 617 | 1,244 | 627 |
| 258 | Queens | Woodhaven | 599 | 1,387 | 788 |
| 265 | N/A | Outside of NYC | 592 | 18,535 | 17,943 |
| 241 | Bronx | Van Cortlandt Village | 588 | 1,407 | 819 |
| 202 | Manhattan | Roosevelt Island | 585 | 2,268 | 1,683 |
| 254 | Bronx | Williamsbridge/Olinville | 576 | 1,142 | 566 |
| 182 | Bronx | Parkchester | 574 | 851 | 277 |
| 18 | Bronx | Bedford Park | 538 | 1,347 | 809 |
| 200 | Bronx | Riverdale/North Riverdale/Fieldston | 538 | 2,198 | 1,660 |
| 248 | Bronx | West Farms/Bronx River | 519 | 746 | 227 |
| 160 | Queens | Middle Village | 511 | 1,693 | 1,182 |
| 126 | Bronx | Hunts Point | 510 | 941 | 431 |
| 217 | Brooklyn | South Williamsburg | 509 | 1,717 | 1,208 |
| 51 | Bronx | Co-Op City | 501 | 908 | 407 |
| 78 | Bronx | East Tremont | 496 | 1,140 | 644 |
| 102 | Queens | Glendale | 465 | 1,220 | 755 |
| 259 | Bronx | Woodlawn/Wakefield | 457 | 899 | 442 |
| 173 | Queens | North Corona | 455 | 1,022 | 567 |
| 219 | Queens | Springfield Gardens South | 449 | 1,290 | 841 |
| 77 | Brooklyn | East New York/Pennsylvania Avenue | 446 | 802 | 356 |
| 174 | Bronx | Norwood | 446 | 1,434 | 988 |
| 191 | Queens | Queens Village | 420 | 962 | 542 |
| 250 | Bronx | Westchester Village/Unionport | 405 | 713 | 308 |
| 208 | Bronx | Schuylerville/Edgewater Park | 401 | 1,167 | 766 |
| 47 | Bronx | Claremont/Bathgate | 398 | 785 | 387 |
| 227 | Brooklyn | Sunset Park East | 393 | 1,350 | 957 |
| 136 | Bronx | Kingsbridge Heights | 391 | 847 | 456 |
| 26 | Brooklyn | Borough Park | 390 | 1,489 | 1,099 |
| 205 | Queens | Saint Albans | 380 | 1,211 | 831 |
| 147 | Bronx | Longwood | 374 | 730 | 356 |
| 131 | Queens | Jamaica Estates | 373 | 899 | 526 |
| 121 | Queens | Hillcrest/Pomonok | 363 | 1,147 | 784 |
| 155 | Brooklyn | Marine Park/Mill Basin | 363 | 1,184 | 821 |
| 60 | Bronx | Crotona Park East | 362 | 514 | 152 |
| 124 | Queens | Howard Beach | 355 | 1,019 | 664 |
| 135 | Queens | Kew Gardens Hills | 350 | 1,421 | 1,071 |
| 20 | Bronx | Belmont | 324 | 1,050 | 726 |
| 190 | Brooklyn | Prospect Park | 307 | 689 | 382 |
| 165 | Brooklyn | Midwood | 306 | 1,277 | 971 |
| 81 | Bronx | Eastchester | 299 | 641 | 342 |
| 242 | Bronx | Van Nest/Morris Park | 290 | 943 | 653 |
| 55 | Brooklyn | Coney Island | 270 | 905 | 635 |
| 22 | Brooklyn | Bensonhurst West | 266 | 1,212 | 946 |
| 185 | Bronx | Pelham Parkway | 263 | 1,154 | 891 |
| 94 | Bronx | Fordham South | 261 | 529 | 268 |
| 32 | Bronx | Bronxdale | 250 | 643 | 393 |
| 53 | Queens | College Point | 247 | 857 | 610 |
| 194 | Manhattan | Randalls Island | 246 | 1,072 | 826 |
| 67 | Brooklyn | Dyker Heights | 244 | 897 | 653 |
| 180 | Queens | Ozone Park | 242 | 679 | 437 |
| 218 | Queens | Springfield Gardens North | 233 | 974 | 741 |
| 19 | Queens | Bellerose | 222 | 610 | 388 |
| 210 | Brooklyn | Sheepshead Bay | 214 | 839 | 625 |
| 128 | Manhattan | Inwood Hill Park | 210 | 766 | 556 |
| 171 | Queens | Murray Hill-Queens | 203 | 875 | 672 |
| 16 | Queens | Bayside | 198 | 955 | 757 |
| 192 | Queens | Queensboro Hill | 198 | 657 | 459 |
| 123 | Brooklyn | Homecrest | 193 | 841 | 648 |
| 3 | Bronx | Allerton/Pelham Gardens | 187 | 617 | 430 |
| 203 | Queens | Rosedale | 187 | 778 | 591 |
| 101 | Queens | Glen Oaks | 186 | 455 | 269 |
| ... first 200 of 265 rows |  |  |  |  |  |

## Most frequent zone-to-zone routes

*Which origin-destination pairs are the most common?*

- **top_route**: Upper East Side South -> Upper East Side North
- **top_route_trips**: 28,807

![Most frequent zone-to-zone routes](charts/top_routes.png)

| pu_zone | pu_borough | do_zone | do_borough | trips | fare_median | duration_median_min | distance_median_mi |
|---|---|---|---|---|---|---|---|
| Upper East Side South | Manhattan | Upper East Side North | Manhattan | 28,807 | 8.6 | 7.12 | 1 |
| Upper East Side North | Manhattan | Upper East Side South | Manhattan | 24,513 | 10 | 9.12 | 0.99 |
| Upper East Side South | Manhattan | Upper East Side South | Manhattan | 17,980 | 7.2 | 5.38 | 0.59 |
| Upper East Side North | Manhattan | Upper East Side North | Manhattan | 16,542 | 6.5 | 4.38 | 0.57 |
| Midtown Center | Manhattan | Upper East Side South | Manhattan | 11,991 | 10.7 | 9.88 | 1 |
| Upper East Side South | Manhattan | Midtown Center | Manhattan | 11,107 | 10.7 | 10.1 | 1 |
| Midtown Center | Manhattan | Upper East Side North | Manhattan | 9,908 | 14.2 | 14.2 | 1.84 |
| Lincoln Square East | Manhattan | Upper West Side South | Manhattan | 9,521 | 7.9 | 6.2 | 0.95 |
| Upper East Side South | Manhattan | Midtown East | Manhattan | 9,441 | 10 | 8.87 | 0.9 |
| Upper West Side South | Manhattan | Lincoln Square East | Manhattan | 9,037 | 7.9 | 6.27 | 0.84 |
| Upper West Side South | Manhattan | Upper West Side North | Manhattan | 8,664 | 7.2 | 5.1 | 0.8 |
| Upper East Side North | Manhattan | Midtown Center | Manhattan | 8,605 | 15.6 | 16.1 | 1.81 |
| Lenox Hill West | Manhattan | Upper East Side North | Manhattan | 8,540 | 8.6 | 7.73 | 1.03 |
| Lincoln Square East | Manhattan | Upper East Side South | Manhattan | 8,194 | 10.7 | 9.85 | 1.29 |
| Upper East Side South | Manhattan | Lincoln Square East | Manhattan | 8,067 | 11.4 | 10.8 | 1.2 |

## Monthly seasonality

*How do demand and fares change across the year?*

- **months**: 12
- **peak_month**: 2026-10
- **peak_demand_index**: 1.12
- **low_month**: 2026-08
- **low_demand_index**: 0.852
- **fare_mean_low_month**: 2025-11
- **fare_mean_low**: 19.5
- **fare_mean_high_month**: 2026-09
- **fare_mean_high**: 23

![Monthly seasonality](charts/monthly_trend.png)

| month | trips | days | fare_mean | distance_mean_mi | trips_per_day | demand_index |
|---|---|---|---|---|---|---|
| 2025-11 | 3,629,437 | 30 | 19.5 | 3.53 | 120,981 | 1.01 |
| 2025-12 | 4,034,292 | 31 | 22.4 | 3.53 | 130,138 | 1.09 |
| 2026-01 | 3,504,272 | 31 | 21 | 3.5 | 113,041 | 0.947 |
| 2026-02 | 3,199,374 | 28 | 21.8 | 3.44 | 114,263 | 0.957 |
| 2026-03 | 3,749,059 | 31 | 21.3 | 3.51 | 120,937 | 1.01 |
| 2026-04 | 3,661,053 | 30 | 21 | 3.53 | 122,035 | 1.02 |
| 2026-05 | 3,898,297 | 31 | 21.4 | 3.52 | 125,752 | 1.05 |
| 2026-06 | 3,632,166 | 30 | 21.3 | 3.4 | 121,072 | 1.01 |
| 2026-07 | 3,333,082 | 31 | 21 | 3.58 | 107,519 | 0.901 |
| 2026-08 | 3,151,642 | 31 | 21 | 3.72 | 101,666 | 0.852 |
| 2026-09 | 3,655,738 | 30 | 23 | 3.68 | 121,858 | 1.02 |
| 2026-10 | 4,131,198 | 31 | 22.8 | 3.65 | 133,264 | 1.12 |

## Not answerable from this source

- **Rider wait time (request to pickup)** - NYC yellow taxi does not record: request_at.
- **Driver earnings by pickup zone** - NYC yellow taxi does not record: driver_pay.
- **Company comparison** - NYC yellow taxi does not record: driver_pay, request_at.
- **Cancellations** - TLC trip files contain completed trips only; cancelled requests never appear. Instead: rider wait time by hour (wait_time) shows when the dispatch system is strained.
- **Best and worst drivers** - Records are de-identified: there is no driver or vehicle identifier. Instead: earnings by pickup zone (zone_earnings) and by company (provider_comparison).
- **Best and worst riders** - Records are de-identified: there is no rider identifier. Instead: tip rate and fare distribution (fare_summary, fare_distribution).

