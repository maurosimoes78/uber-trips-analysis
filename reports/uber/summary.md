# Uber (NYC) - 2026-10

16,263,885 trips analysed out of 16,273,187 records.

## Cleaning

| step | rule | rows removed |
|---|---|---:|
| derive | add duration, wait time, hour, weekday and date | 0 |
| within_period | pickup in [2026-10-01, 2026-11-01) | 0 |
| duration | 1 < duration_min <= 240 min | 1,466 |
| distance | 0 < distance_mi <= 100 mi | 3,567 |
| fare | 0 < fare <= 500 USD | 4,266 |
| plausible_speed | average speed <= 80 mph | 3 |

## Trips by hour of day

*At what time of day are there more trips?*

- **peak_hour**: 18
- **peak_trips_per_day**: 30,993
- **quietest_hour**: 3
- **quietest_trips_per_day**: 7,472

![Trips by hour of day](charts/trips_by_hour.png)

| hour | trips | trips_per_day | share |
|---|---|---|---|
| 0 | 566,347 | 18,269 | 0.0348 |
| 1 | 392,721 | 12,668 | 0.0241 |
| 2 | 286,826 | 9,252 | 0.0176 |
| 3 | 231,631 | 7,472 | 0.0142 |
| 4 | 244,301 | 7,881 | 0.015 |
| 5 | 298,485 | 9,629 | 0.0184 |
| 6 | 459,730 | 14,830 | 0.0283 |
| 7 | 719,727 | 23,217 | 0.0443 |
| 8 | 856,796 | 27,639 | 0.0527 |
| 9 | 767,288 | 24,751 | 0.0472 |
| 10 | 694,578 | 22,406 | 0.0427 |
| 11 | 682,123 | 22,004 | 0.0419 |
| 12 | 692,506 | 22,339 | 0.0426 |
| 13 | 725,325 | 23,398 | 0.0446 |
| 14 | 799,854 | 25,802 | 0.0492 |
| 15 | 815,119 | 26,294 | 0.0501 |
| 16 | 831,162 | 26,812 | 0.0511 |
| 17 | 910,022 | 29,356 | 0.056 |
| 18 | 960,771 | 30,993 | 0.0591 |
| 19 | 935,674 | 30,183 | 0.0575 |
| 20 | 893,120 | 28,810 | 0.0549 |
| 21 | 880,693 | 28,409 | 0.0542 |
| 22 | 851,352 | 27,463 | 0.0523 |
| 23 | 767,734 | 24,766 | 0.0472 |

## Average trips by weekday and hour

*Which weekday/hour slots are the busiest?*

- **busiest_slot**: Sat 23:00
- **busiest_slot_avg_trips**: 37,550
- **busiest_weekday**: Sat
- **quietest_weekday**: Mon

![Average trips by weekday and hour](charts/weekday_hour.png)

| weekday | days | hour | trips | avg_trips | day |
|---|---|---|---|---|---|
| 0 | 4 | 0 | 46,288 | 11,572 | Mon |
| 0 | 4 | 1 | 25,884 | 6,471 | Mon |
| 0 | 4 | 2 | 16,646 | 4,162 | Mon |
| 0 | 4 | 3 | 16,347 | 4,087 | Mon |
| 0 | 4 | 4 | 24,215 | 6,054 | Mon |
| 0 | 4 | 5 | 38,011 | 9,503 | Mon |
| 0 | 4 | 6 | 61,232 | 15,308 | Mon |
| 0 | 4 | 7 | 93,658 | 23,414 | Mon |
| 0 | 4 | 8 | 113,535 | 28,384 | Mon |
| 0 | 4 | 9 | 93,645 | 23,411 | Mon |
| 0 | 4 | 10 | 78,096 | 19,524 | Mon |
| 0 | 4 | 11 | 74,878 | 18,720 | Mon |
| 0 | 4 | 12 | 74,980 | 18,745 | Mon |
| 0 | 4 | 13 | 79,407 | 19,852 | Mon |
| 0 | 4 | 14 | 89,014 | 22,254 | Mon |
| 0 | 4 | 15 | 92,319 | 23,080 | Mon |
| 0 | 4 | 16 | 91,440 | 22,860 | Mon |
| 0 | 4 | 17 | 100,568 | 25,142 | Mon |
| 0 | 4 | 18 | 102,267 | 25,567 | Mon |
| 0 | 4 | 19 | 95,145 | 23,786 | Mon |
| 0 | 4 | 20 | 91,095 | 22,774 | Mon |
| 0 | 4 | 21 | 90,902 | 22,726 | Mon |
| 0 | 4 | 22 | 80,448 | 20,112 | Mon |
| 0 | 4 | 23 | 64,177 | 16,044 | Mon |
| 1 | 4 | 0 | 40,668 | 10,167 | Tue |
| 1 | 4 | 1 | 22,040 | 5,510 | Tue |
| 1 | 4 | 2 | 14,632 | 3,658 | Tue |
| 1 | 4 | 3 | 13,236 | 3,309 | Tue |
| 1 | 4 | 4 | 20,700 | 5,175 | Tue |
| 1 | 4 | 5 | 36,041 | 9,010 | Tue |
| 1 | 4 | 6 | 61,675 | 15,419 | Tue |
| 1 | 4 | 7 | 104,827 | 26,207 | Tue |
| 1 | 4 | 8 | 122,051 | 30,513 | Tue |
| 1 | 4 | 9 | 99,018 | 24,754 | Tue |
| 1 | 4 | 10 | 80,601 | 20,150 | Tue |
| 1 | 4 | 11 | 76,141 | 19,035 | Tue |
| 1 | 4 | 12 | 75,130 | 18,782 | Tue |
| 1 | 4 | 13 | 80,724 | 20,181 | Tue |
| 1 | 4 | 14 | 91,809 | 22,952 | Tue |
| 1 | 4 | 15 | 94,415 | 23,604 | Tue |
| 1 | 4 | 16 | 93,365 | 23,341 | Tue |
| 1 | 4 | 17 | 106,928 | 26,732 | Tue |
| 1 | 4 | 18 | 111,010 | 27,752 | Tue |
| 1 | 4 | 19 | 103,593 | 25,898 | Tue |
| 1 | 4 | 20 | 101,443 | 25,361 | Tue |
| 1 | 4 | 21 | 100,437 | 25,109 | Tue |
| 1 | 4 | 22 | 91,833 | 22,958 | Tue |
| 1 | 4 | 23 | 72,216 | 18,054 | Tue |
| 2 | 4 | 0 | 46,372 | 11,593 | Wed |
| 2 | 4 | 1 | 26,299 | 6,575 | Wed |
| 2 | 4 | 2 | 17,294 | 4,324 | Wed |
| 2 | 4 | 3 | 15,226 | 3,806 | Wed |
| 2 | 4 | 4 | 22,333 | 5,583 | Wed |
| 2 | 4 | 5 | 37,249 | 9,312 | Wed |
| 2 | 4 | 6 | 64,201 | 16,050 | Wed |
| 2 | 4 | 7 | 109,861 | 27,465 | Wed |
| 2 | 4 | 8 | 129,997 | 32,499 | Wed |
| 2 | 4 | 9 | 105,252 | 26,313 | Wed |
| 2 | 4 | 10 | 86,018 | 21,504 | Wed |
| 2 | 4 | 11 | 81,767 | 20,442 | Wed |
| 2 | 4 | 12 | 86,636 | 21,659 | Wed |
| 2 | 4 | 13 | 87,552 | 21,888 | Wed |
| 2 | 4 | 14 | 99,658 | 24,914 | Wed |
| 2 | 4 | 15 | 101,813 | 25,453 | Wed |
| 2 | 4 | 16 | 102,776 | 25,694 | Wed |
| 2 | 4 | 17 | 117,462 | 29,366 | Wed |
| 2 | 4 | 18 | 122,742 | 30,686 | Wed |
| 2 | 4 | 19 | 115,938 | 28,984 | Wed |
| 2 | 4 | 20 | 112,973 | 28,243 | Wed |
| 2 | 4 | 21 | 112,649 | 28,162 | Wed |
| 2 | 4 | 22 | 102,074 | 25,518 | Wed |
| 2 | 4 | 23 | 85,222 | 21,306 | Wed |
| 3 | 5 | 0 | 69,899 | 13,980 | Thu |
| 3 | 5 | 1 | 39,682 | 7,936 | Thu |
| 3 | 5 | 2 | 26,080 | 5,216 | Thu |
| 3 | 5 | 3 | 22,599 | 4,520 | Thu |
| 3 | 5 | 4 | 31,959 | 6,392 | Thu |
| 3 | 5 | 5 | 50,200 | 10,040 | Thu |
| 3 | 5 | 6 | 84,456 | 16,891 | Thu |
| 3 | 5 | 7 | 139,419 | 27,884 | Thu |
| 3 | 5 | 8 | 165,676 | 33,135 | Thu |
| 3 | 5 | 9 | 139,108 | 27,822 | Thu |
| 3 | 5 | 10 | 114,022 | 22,804 | Thu |
| 3 | 5 | 11 | 106,188 | 21,238 | Thu |
| 3 | 5 | 12 | 106,427 | 21,285 | Thu |
| 3 | 5 | 13 | 114,125 | 22,825 | Thu |
| 3 | 5 | 14 | 130,813 | 26,163 | Thu |
| 3 | 5 | 15 | 131,770 | 26,354 | Thu |
| 3 | 5 | 16 | 135,969 | 27,194 | Thu |
| 3 | 5 | 17 | 156,107 | 31,221 | Thu |
| 3 | 5 | 18 | 164,183 | 32,837 | Thu |
| 3 | 5 | 19 | 154,525 | 30,905 | Thu |
| 3 | 5 | 20 | 147,258 | 29,452 | Thu |
| 3 | 5 | 21 | 148,356 | 29,671 | Thu |
| 3 | 5 | 22 | 142,331 | 28,466 | Thu |
| 3 | 5 | 23 | 122,929 | 24,586 | Thu |
| 4 | 5 | 0 | 88,576 | 17,715 | Fri |
| 4 | 5 | 1 | 57,494 | 11,499 | Fri |
| 4 | 5 | 2 | 38,166 | 7,633 | Fri |
| 4 | 5 | 3 | 30,020 | 6,004 | Fri |
| 4 | 5 | 4 | 37,005 | 7,401 | Fri |
| 4 | 5 | 5 | 51,032 | 10,206 | Fri |
| 4 | 5 | 6 | 84,114 | 16,823 | Fri |
| 4 | 5 | 7 | 137,846 | 27,569 | Fri |
| 4 | 5 | 8 | 162,625 | 32,525 | Fri |
| 4 | 5 | 9 | 130,550 | 26,110 | Fri |
| 4 | 5 | 10 | 112,009 | 22,402 | Fri |
| 4 | 5 | 11 | 113,011 | 22,602 | Fri |
| 4 | 5 | 12 | 117,044 | 23,409 | Fri |
| 4 | 5 | 13 | 124,403 | 24,881 | Fri |
| 4 | 5 | 14 | 140,721 | 28,144 | Fri |
| 4 | 5 | 15 | 139,426 | 27,885 | Fri |
| 4 | 5 | 16 | 143,213 | 28,643 | Fri |
| 4 | 5 | 17 | 162,364 | 32,473 | Fri |
| 4 | 5 | 18 | 179,718 | 35,944 | Fri |
| 4 | 5 | 19 | 183,248 | 36,650 | Fri |
| 4 | 5 | 20 | 169,381 | 33,876 | Fri |
| 4 | 5 | 21 | 166,033 | 33,207 | Fri |
| 4 | 5 | 22 | 171,760 | 34,352 | Fri |
| 4 | 5 | 23 | 169,484 | 33,897 | Fri |
| 5 | 5 | 0 | 148,032 | 29,606 | Sat |
| 5 | 5 | 1 | 121,191 | 24,238 | Sat |
| 5 | 5 | 2 | 95,453 | 19,091 | Sat |
| 5 | 5 | 3 | 73,148 | 14,630 | Sat |
| 5 | 5 | 4 | 59,486 | 11,897 | Sat |
| 5 | 5 | 5 | 48,357 | 9,671 | Sat |
| 5 | 5 | 6 | 59,945 | 11,989 | Sat |
| 5 | 5 | 7 | 78,102 | 15,620 | Sat |
| 5 | 5 | 8 | 97,236 | 19,447 | Sat |
| 5 | 5 | 9 | 116,055 | 23,211 | Sat |
| 5 | 5 | 10 | 125,073 | 25,015 | Sat |
| 5 | 5 | 11 | 129,653 | 25,931 | Sat |
| 5 | 5 | 12 | 131,370 | 26,274 | Sat |
| 5 | 5 | 13 | 134,572 | 26,914 | Sat |
| 5 | 5 | 14 | 143,227 | 28,645 | Sat |
| 5 | 5 | 15 | 150,306 | 30,061 | Sat |
| 5 | 5 | 16 | 157,014 | 31,403 | Sat |
| 5 | 5 | 17 | 160,350 | 32,070 | Sat |
| 5 | 5 | 18 | 174,052 | 34,810 | Sat |
| 5 | 5 | 19 | 183,939 | 36,788 | Sat |
| 5 | 5 | 20 | 179,572 | 35,914 | Sat |
| 5 | 5 | 21 | 176,265 | 35,253 | Sat |
| 5 | 5 | 22 | 184,910 | 36,982 | Sat |
| 5 | 5 | 23 | 187,752 | 37,550 | Sat |
| 6 | 4 | 0 | 126,512 | 31,628 | Sun |
| 6 | 4 | 1 | 100,131 | 25,033 | Sun |
| 6 | 4 | 2 | 78,555 | 19,639 | Sun |
| 6 | 4 | 3 | 61,055 | 15,264 | Sun |
| 6 | 4 | 4 | 48,603 | 12,151 | Sun |
| 6 | 4 | 5 | 37,595 | 9,399 | Sun |
| 6 | 4 | 6 | 44,107 | 11,027 | Sun |
| 6 | 4 | 7 | 56,014 | 14,004 | Sun |
| 6 | 4 | 8 | 65,676 | 16,419 | Sun |
| 6 | 4 | 9 | 83,660 | 20,915 | Sun |
| 6 | 4 | 10 | 98,759 | 24,690 | Sun |
| 6 | 4 | 11 | 100,485 | 25,121 | Sun |
| 6 | 4 | 12 | 100,919 | 25,230 | Sun |
| 6 | 4 | 13 | 104,542 | 26,136 | Sun |
| 6 | 4 | 14 | 104,612 | 26,153 | Sun |
| 6 | 4 | 15 | 105,070 | 26,268 | Sun |
| 6 | 4 | 16 | 107,385 | 26,846 | Sun |
| 6 | 4 | 17 | 106,243 | 26,561 | Sun |
| 6 | 4 | 18 | 106,799 | 26,700 | Sun |
| 6 | 4 | 19 | 99,286 | 24,822 | Sun |
| 6 | 4 | 20 | 91,398 | 22,850 | Sun |
| 6 | 4 | 21 | 86,051 | 21,513 | Sun |
| 6 | 4 | 22 | 77,996 | 19,499 | Sun |
| 6 | 4 | 23 | 65,954 | 16,488 | Sun |

## Trips per day

*How does demand move across the days of the month?*

- **mean_daily_trips**: 524,642
- **busiest_day**: 2026-10-31
- **busiest_day_trips**: 715,511
- **quietest_day**: 2026-10-05
- **quietest_day_trips**: 417,170

![Trips per day](charts/daily_trips.png)

| date | trips | fare_revenue | weekday | day |
|---|---|---|---|---|
| 2026-10-01 | 530,587 | 16,085,485 | 3 | Thu |
| 2026-10-02 | 574,142 | 16,594,083 | 4 | Fri |
| 2026-10-03 | 600,154 | 16,442,626 | 5 | Sat |
| 2026-10-04 | 496,494 | 14,381,704 | 6 | Sun |
| 2026-10-05 | 417,170 | 12,681,821 | 0 | Mon |
| 2026-10-06 | 448,191 | 13,710,339 | 1 | Tue |
| 2026-10-07 | 481,009 | 14,828,571 | 2 | Wed |
| 2026-10-08 | 507,605 | 16,466,888 | 3 | Thu |
| 2026-10-09 | 523,494 | 15,821,674 | 4 | Fri |
| 2026-10-10 | 545,822 | 15,471,113 | 5 | Sat |
| 2026-10-11 | 541,418 | 15,788,039 | 6 | Sun |
| 2026-10-12 | 417,662 | 11,836,392 | 0 | Mon |
| 2026-10-13 | 430,502 | 13,557,126 | 1 | Tue |
| 2026-10-14 | 479,369 | 14,740,648 | 2 | Wed |
| 2026-10-15 | 509,667 | 16,619,815 | 3 | Thu |
| 2026-10-16 | 579,149 | 16,497,939 | 4 | Fri |
| 2026-10-17 | 637,254 | 16,662,460 | 5 | Sat |
| 2026-10-18 | 523,402 | 14,770,471 | 6 | Sun |
| 2026-10-19 | 457,175 | 13,350,721 | 0 | Mon |
| 2026-10-20 | 469,824 | 14,518,229 | 1 | Tue |
| 2026-10-21 | 517,947 | 15,781,800 | 2 | Wed |
| 2026-10-22 | 549,531 | 16,927,111 | 3 | Thu |
| 2026-10-23 | 587,596 | 16,464,711 | 4 | Fri |
| 2026-10-24 | 616,319 | 16,523,837 | 5 | Sat |
| 2026-10-25 | 496,093 | 14,479,896 | 6 | Sun |
| 2026-10-26 | 442,190 | 12,964,254 | 0 | Mon |
| 2026-10-27 | 466,016 | 14,027,974 | 1 | Tue |
| 2026-10-28 | 511,039 | 15,182,758 | 2 | Wed |
| 2026-10-29 | 546,691 | 16,883,885 | 3 | Thu |
| 2026-10-30 | 644,862 | 18,178,959 | 4 | Fri |
| 2026-10-31 | 715,511 | 20,461,499 | 5 | Sat |

## Fare summary

*What is the average cost of a trip?*

- **trips**: 16,263,885
- **fare_mean**: 29.4
- **fare_median**: 20.6
- **fare_p10**: 8.41
- **fare_p90**: 60.3
- **total_mean**: 36.9
- **tip_mean**: 1.29
- **tipped_share**: 0.183
- **tip_rate**: 0.044
- **fare_per_mile**: 5.94
- **fare_per_minute**: 1.43
- **distance_mean_mi**: 4.96
- **duration_mean_min**: 20.6

> Fare is the base passenger fare, before tolls, taxes, surcharges and tips.

| trips | fare_mean | fare_median | fare_p10 | fare_p90 | total_mean | tip_mean | tipped_share | tip_rate | fare_per_mile | fare_per_minute | distance_mean_mi | duration_mean_min |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 16,263,885 | 29.4 | 20.6 | 8.41 | 60.3 | 36.9 | 1.29 | 0.183 | 0.0438 | 5.94 | 1.43 | 4.96 | 20.6 |

## Fare distribution

*How are fares distributed?*

- **modal_bin**: $8-10
- **share_above_upper**: 0.0176
- **upper_usd**: 120

![Fare distribution](charts/fare_distribution.png)

| bin_start | trips | share |
|---|---|---|
| 0 | 490 | 3.01e-05 |
| 2 | 22,724 | 0.0014 |
| 4 | 389,475 | 0.0239 |
| 6 | 957,203 | 0.0589 |
| 8 | 1,294,514 | 0.0796 |
| 10 | 1,260,705 | 0.0775 |
| 12 | 1,119,360 | 0.0688 |
| 14 | 985,758 | 0.0606 |
| 16 | 1,042,642 | 0.0641 |
| 18 | 834,816 | 0.0513 |
| 20 | 774,527 | 0.0476 |
| 22 | 709,415 | 0.0436 |
| 24 | 610,831 | 0.0376 |
| 26 | 561,252 | 0.0345 |
| 28 | 513,696 | 0.0316 |
| 30 | 446,188 | 0.0274 |
| 32 | 386,718 | 0.0238 |
| 34 | 361,837 | 0.0222 |
| 36 | 313,369 | 0.0193 |
| 38 | 287,767 | 0.0177 |
| 40 | 254,554 | 0.0157 |
| 42 | 233,491 | 0.0144 |
| 44 | 210,164 | 0.0129 |
| 46 | 198,477 | 0.0122 |
| 48 | 177,510 | 0.0109 |
| 50 | 158,051 | 0.00972 |
| 52 | 146,374 | 0.009 |
| 54 | 134,772 | 0.00829 |
| 56 | 123,209 | 0.00758 |
| 58 | 110,705 | 0.00681 |
| 60 | 101,474 | 0.00624 |
| 62 | 93,280 | 0.00574 |
| 64 | 90,139 | 0.00554 |
| 66 | 82,185 | 0.00505 |
| 68 | 75,460 | 0.00464 |
| 70 | 70,797 | 0.00435 |
| 72 | 66,882 | 0.00411 |
| 74 | 61,919 | 0.00381 |
| 76 | 57,649 | 0.00354 |
| 78 | 53,158 | 0.00327 |
| 80 | 49,476 | 0.00304 |
| 82 | 48,232 | 0.00297 |
| 84 | 43,907 | 0.0027 |
| 86 | 41,261 | 0.00254 |
| 88 | 39,795 | 0.00245 |
| 90 | 37,058 | 0.00228 |
| 92 | 35,076 | 0.00216 |
| 94 | 33,066 | 0.00203 |
| 96 | 31,482 | 0.00194 |
| 98 | 29,050 | 0.00179 |
| 100 | 28,228 | 0.00174 |
| 102 | 26,392 | 0.00162 |
| 104 | 24,596 | 0.00151 |
| 106 | 23,432 | 0.00144 |
| 108 | 21,642 | 0.00133 |
| 110 | 20,478 | 0.00126 |
| 112 | 19,171 | 0.00118 |
| 114 | 18,333 | 0.00113 |
| 116 | 16,878 | 0.00104 |
| 118 | 302,795 | 0.0186 |

## Fare by trip distance

*How does the fare grow with trip distance (mi)?*

- **pearson_r**: 0.837
- **share_outside_bins**: 0.0072

![Fare by trip distance](charts/fare_by_distance.png)

| trips | measure_median | fare_p25 | fare_median | fare_p75 | lo | hi |
|---|---|---|---|---|---|---|
| 1,864,535 | 0.77 | 6.8 | 8.38 | 11.2 | 0 | 1 |
| 4,108,400 | 1.44 | 9.4 | 12.2 | 17 | 1 | 2 |
| 2,461,321 | 2.43 | 13.7 | 17.3 | 23.3 | 2 | 3 |
| 1,615,979 | 3.45 | 17.3 | 21.7 | 28.4 | 3 | 4 |
| 1,143,433 | 4.46 | 20.1 | 25.6 | 33.2 | 4 | 5 |
| 846,211 | 5.46 | 22.4 | 28.7 | 37.8 | 5 | 6 |
| 1,187,605 | 6.9 | 26 | 33.3 | 43.7 | 6 | 8 |
| 895,980 | 8.97 | 32.3 | 42 | 56.2 | 8 | 10 |
| 621,584 | 10.8 | 37.9 | 49.1 | 64.5 | 10 | 12 |
| 503,596 | 13.3 | 43.2 | 55.2 | 71.8 | 12 | 15 |
| 626,735 | 17.3 | 59 | 77.3 | 100 | 15 | 20 |
| 183,853 | 21.8 | 71.4 | 91 | 114 | 20 | 25 |
| 87,955 | 27.1 | 90.6 | 113 | 140 | 25 | 30 |

## Fare by trip duration

*How does the fare grow with trip duration (min)?*

- **pearson_r**: 0.809
- **share_outside_bins**: 0.0033

![Fare by trip duration](charts/fare_by_duration.png)

| trips | measure_median | fare_p25 | fare_median | fare_p75 | lo | hi |
|---|---|---|---|---|---|---|
| 781,323 | 4.05 | 6.12 | 7.27 | 8.95 | 0 | 5 |
| 3,291,809 | 7.65 | 8.05 | 10.1 | 12.8 | 5 | 10 |
| 3,203,432 | 12.4 | 12.2 | 15.3 | 19.6 | 10 | 15 |
| 2,505,585 | 17.3 | 17 | 21.1 | 26.9 | 15 | 20 |
| 1,863,192 | 22.3 | 21.7 | 27.3 | 35.2 | 20 | 25 |
| 1,347,510 | 27.3 | 26.7 | 33.9 | 44.3 | 25 | 30 |
| 1,635,482 | 34.1 | 33.6 | 43.6 | 58 | 30 | 40 |
| 814,517 | 44.1 | 45 | 59 | 79.4 | 40 | 50 |
| 408,251 | 54.2 | 56.9 | 75.4 | 100 | 50 | 60 |
| 265,637 | 65.6 | 71.8 | 93.8 | 123 | 60 | 75 |
| 93,867 | 80.6 | 90.6 | 115 | 152 | 75 | 90 |

## Linear fare model

*How much does each extra mile and minute add to the fare?*

- **base_usd**: 1.4
- **per_mile_usd**: 2.58
- **per_minute_usd**: 0.74
- **r_squared**: 0.759

| term | coefficient |
|---|---|
| base | 1.4 |
| per_mile | 2.58 |
| per_minute | 0.74 |

## Rider wait time (request to pickup)

*How long do riders wait for a car, and when is it worst?*

- **wait_median_min**: 4.5
- **wait_p90_min**: 10.6
- **worst_hour**: 7
- **worst_hour_median_min**: 5.8
- **excluded_share**: 0.0107

> Waits outside 0-60 min (scheduled rides) or missing are excluded.

![Rider wait time (request to pickup)](charts/wait_time.png)

| request_hour | wait_median_min | wait_p90_min | trips |
|---|---|---|---|
| 0 | 4.77 | 11.1 | 536,080 |
| 1 | 4.48 | 10.3 | 380,757 |
| 2 | 4.68 | 10.8 | 277,519 |
| 3 | 5.18 | 12.2 | 229,599 |
| 4 | 5.37 | 12.4 | 232,002 |
| 5 | 5.12 | 12.1 | 300,454 |
| 6 | 5.63 | 13.1 | 475,867 |
| 7 | 5.8 | 13.1 | 734,088 |
| 8 | 4.72 | 10.4 | 814,976 |
| 9 | 3.93 | 8.85 | 740,131 |
| 10 | 3.77 | 8.62 | 677,676 |
| 11 | 3.82 | 8.73 | 675,627 |
| 12 | 4 | 9.23 | 686,986 |
| 13 | 4.25 | 9.88 | 724,776 |
| 14 | 4.32 | 10.2 | 797,645 |
| 15 | 4.25 | 10 | 807,734 |
| 16 | 4.23 | 9.92 | 830,119 |
| 17 | 4.3 | 9.97 | 911,626 |
| 18 | 4.6 | 10.5 | 963,806 |
| 19 | 4.45 | 10.4 | 920,582 |
| 20 | 4.3 | 10.4 | 889,714 |
| 21 | 4.52 | 11 | 883,925 |
| 22 | 4.97 | 11.9 | 851,297 |
| 23 | 5.23 | 12.5 | 747,201 |

## Origin-destination share by borough

*Between which boroughs do people travel?*

- **intra_borough_share**: 0.708
- **outside_or_unknown_share**: 0.046
- **top_flow**: Manhattan -> Manhattan
- **top_flow_share**: 0.259

![Origin-destination share by borough](charts/borough_flows.png)

| pu_borough | do_borough | trips | share |
|---|---|---|---|
| Manhattan | Manhattan | 4,212,595 | 0.259 |
| Brooklyn | Brooklyn | 3,231,236 | 0.199 |
| Queens | Queens | 2,292,233 | 0.141 |
| Bronx | Bronx | 1,553,533 | 0.0955 |
| Manhattan | Queens | 637,138 | 0.0392 |
| Manhattan | Brooklyn | 528,463 | 0.0325 |
| Queens | Manhattan | 515,234 | 0.0317 |
| Brooklyn | Manhattan | 450,628 | 0.0277 |
| Brooklyn | Queens | 441,764 | 0.0272 |
| Queens | Brooklyn | 405,239 | 0.0249 |
| Manhattan | N/A | 362,024 | 0.0223 |
| Manhattan | Bronx | 335,211 | 0.0206 |
| Bronx | Manhattan | 311,790 | 0.0192 |
| Staten Island | Staten Island | 218,398 | 0.0134 |
| Queens | N/A | 217,850 | 0.0134 |
| Bronx | N/A | 119,791 | 0.00737 |
| Manhattan | EWR | 105,988 | 0.00652 |
| Bronx | Queens | 69,948 | 0.0043 |
| Queens | Bronx | 68,189 | 0.00419 |
| Brooklyn | N/A | 48,065 | 0.00296 |
| Brooklyn | Bronx | 27,388 | 0.00168 |
| Bronx | Brooklyn | 24,542 | 0.00151 |
| Staten Island | Brooklyn | 19,912 | 0.00122 |
| Brooklyn | Staten Island | 15,476 | 0.000952 |
| Brooklyn | EWR | 13,475 | 0.000829 |
| Manhattan | Staten Island | 8,934 | 0.000549 |
| Staten Island | Manhattan | 6,348 | 0.00039 |
| Staten Island | N/A | 6,045 | 0.000372 |
| Staten Island | EWR | 3,744 | 0.00023 |
| Staten Island | Queens | 3,228 | 0.000198 |
| Queens | EWR | 3,073 | 0.000189 |
| Queens | Staten Island | 2,912 | 0.000179 |
| Bronx | EWR | 1,136 | 6.98e-05 |
| Staten Island | Bronx | 598 | 3.68e-05 |
| Bronx | Staten Island | 496 | 3.05e-05 |
| N/A | Queens | 407 | 2.5e-05 |
| N/A | N/A | 252 | 1.55e-05 |
| Manhattan | Unknown | 184 | 1.13e-05 |
| Brooklyn | Unknown | 104 | 6.39e-06 |
| Queens | Unknown | 88 | 5.41e-06 |
| N/A | Bronx | 76 | 4.67e-06 |
| N/A | Manhattan | 62 | 3.81e-06 |
| N/A | Brooklyn | 41 | 2.52e-06 |
| Bronx | Unknown | 35 | 2.15e-06 |
| Staten Island | Unknown | 8 | 4.92e-07 |
| EWR | EWR | 2 | 1.23e-07 |
| N/A | Staten Island | 1 | 6.15e-08 |
| EWR | N/A | 1 | 6.15e-08 |

## Pickups and drop-offs by taxi zone

*Which zones generate and attract the most trips?*

- **top_pickup_zone**: LaGuardia Airport (Queens)
- **top_pickup_trips**: 340,969
- **top_dropoff_zone**: LaGuardia Airport (Queens)
- **top_dropoff_trips**: 356,857
- **dropoffs_outside_or_unknown_share**: 0.0464

![Pickups and drop-offs by taxi zone](charts/zone_activity.png)

| zone_id | borough | zone | pickups | dropoffs | net_inflow |
|---|---|---|---|---|---|
| 138 | Queens | LaGuardia Airport | 340,969 | 356,857 | 15,888 |
| 132 | Queens | JFK Airport | 286,552 | 317,199 | 30,647 |
| 161 | Manhattan | Midtown Center | 220,223 | 167,938 | -52,285 |
| 230 | Manhattan | Times Sq/Theatre District | 212,481 | 168,298 | -44,183 |
| 79 | Manhattan | East Village | 208,394 | 170,041 | -38,353 |
| 61 | Brooklyn | Crown Heights North | 198,434 | 206,284 | 7,850 |
| 246 | Manhattan | West Chelsea/Hudson Yards | 184,406 | 170,278 | -14,128 |
| 231 | Manhattan | TriBeCa/Civic Center | 182,321 | 153,124 | -29,197 |
| 37 | Brooklyn | Bushwick South | 176,761 | 177,749 | 988 |
| 76 | Brooklyn | East New York | 176,365 | 177,098 | 733 |
| 68 | Manhattan | East Chelsea | 173,493 | 166,672 | -6,821 |
| 234 | Manhattan | Union Sq | 170,857 | 144,135 | -26,722 |
| 148 | Manhattan | Lower East Side | 168,614 | 127,457 | -41,157 |
| 164 | Manhattan | Midtown South | 165,344 | 132,568 | -32,776 |
| 255 | Brooklyn | Williamsburg (North Side) | 157,235 | 146,090 | -11,145 |
| 112 | Brooklyn | Greenpoint | 151,415 | 151,747 | 332 |
| 249 | Manhattan | West Village | 148,512 | 129,871 | -18,641 |
| 237 | Manhattan | Upper East Side South | 147,929 | 135,947 | -11,982 |
| 48 | Manhattan | Clinton East | 146,589 | 114,682 | -31,907 |
| 7 | Queens | Astoria | 143,232 | 144,487 | 1,255 |
| 163 | Manhattan | Midtown North | 142,897 | 116,879 | -26,018 |
| 162 | Manhattan | Midtown East | 142,612 | 132,133 | -10,479 |
| 145 | Queens | Long Island City/Hunters Point | 142,113 | 137,730 | -4,383 |
| 170 | Manhattan | Murray Hill | 141,989 | 133,536 | -8,453 |
| 256 | Brooklyn | Williamsburg (South Side) | 134,338 | 125,128 | -9,210 |
| 181 | Brooklyn | Park Slope | 133,700 | 140,935 | 7,235 |
| 130 | Queens | Jamaica | 128,019 | 129,672 | 1,653 |
| 129 | Queens | Jackson Heights | 127,813 | 118,186 | -9,627 |
| 42 | Manhattan | Central Harlem North | 127,003 | 116,825 | -10,178 |
| 36 | Brooklyn | Bushwick North | 126,921 | 124,234 | -2,687 |
| 82 | Queens | Elmhurst | 124,638 | 122,691 | -1,947 |
| 17 | Brooklyn | Bedford | 124,205 | 125,349 | 1,144 |
| 89 | Brooklyn | Flatbush/Ditmas Park | 123,183 | 127,402 | 4,219 |
| 80 | Brooklyn | East Williamsburg | 123,169 | 121,095 | -2,074 |
| 225 | Brooklyn | Stuyvesant Heights | 122,722 | 127,052 | 4,330 |
| 144 | Manhattan | Little Italy/NoLiTa | 118,789 | 96,689 | -22,100 |
| 107 | Manhattan | Gramercy | 118,615 | 103,942 | -14,673 |
| 188 | Brooklyn | Prospect-Lefferts Gardens | 117,870 | 121,691 | 3,821 |
| 236 | Manhattan | Upper East Side North | 116,540 | 113,777 | -2,763 |
| 39 | Brooklyn | Canarsie | 115,890 | 110,617 | -5,273 |
| 244 | Manhattan | Washington Heights South | 113,778 | 111,800 | -1,978 |
| 95 | Queens | Forest Hills | 112,581 | 115,560 | 2,979 |
| 142 | Manhattan | Lincoln Square East | 110,849 | 101,856 | -8,993 |
| 97 | Brooklyn | Fort Greene | 109,013 | 97,725 | -11,288 |
| 168 | Bronx | Mott Haven/Port Morris | 107,226 | 108,785 | 1,559 |
| 87 | Manhattan | Financial District North | 106,197 | 98,095 | -8,102 |
| 74 | Manhattan | East Harlem North | 105,847 | 102,803 | -3,044 |
| 90 | Manhattan | Flatiron | 105,471 | 90,113 | -15,358 |
| 198 | Queens | Ridgewood | 102,431 | 105,859 | 3,428 |
| 216 | Queens | South Ozone Park | 102,160 | 93,616 | -8,544 |
| 141 | Manhattan | Lenox Hill West | 101,965 | 88,341 | -13,624 |
| 186 | Manhattan | Penn Station/Madison Sq West | 101,492 | 117,499 | 16,007 |
| 114 | Manhattan | Greenwich Village South | 99,872 | 85,889 | -13,983 |
| 75 | Manhattan | East Harlem South | 97,900 | 98,816 | 916 |
| 226 | Queens | Sunnyside | 97,166 | 99,496 | 2,330 |
| 92 | Queens | Flushing | 94,808 | 91,055 | -3,753 |
| 113 | Manhattan | Greenwich Village North | 94,792 | 79,847 | -14,945 |
| 35 | Brooklyn | Brownsville | 94,559 | 88,683 | -5,876 |
| 211 | Manhattan | SoHo | 94,547 | 86,446 | -8,101 |
| 41 | Manhattan | Central Harlem | 94,415 | 86,779 | -7,636 |
| 239 | Manhattan | Upper West Side South | 94,234 | 86,974 | -7,260 |
| 158 | Manhattan | Meatpacking/West Village West | 93,645 | 83,497 | -10,148 |
| 100 | Manhattan | Garment District | 92,578 | 68,054 | -24,524 |
| 49 | Brooklyn | Clinton Hill | 90,876 | 91,684 | 808 |
| 14 | Brooklyn | Bay Ridge | 90,261 | 94,969 | 4,708 |
| 229 | Manhattan | Sutton Place/Turtle Bay North | 89,734 | 70,978 | -18,756 |
| 25 | Brooklyn | Boerum Hill | 88,822 | 77,916 | -10,906 |
| 140 | Manhattan | Lenox Hill East | 86,938 | 91,146 | 4,208 |
| 247 | Bronx | West Concourse | 86,190 | 79,400 | -6,790 |
| 243 | Manhattan | Washington Heights North | 84,194 | 78,100 | -6,094 |
| 228 | Brooklyn | Sunset Park West | 84,088 | 90,391 | 6,303 |
| 233 | Manhattan | UN/Turtle Bay South | 84,054 | 75,591 | -8,463 |
| 263 | Manhattan | Yorkville West | 84,032 | 76,261 | -7,771 |
| 69 | Bronx | East Concourse/Concourse Village | 83,834 | 82,001 | -1,833 |
| 50 | Manhattan | Clinton West | 83,352 | 68,864 | -14,488 |
| 26 | Brooklyn | Borough Park | 82,698 | 86,007 | 3,309 |
| 137 | Manhattan | Kips Bay | 82,615 | 83,431 | 816 |
| 254 | Bronx | Williamsbridge/Olinville | 80,173 | 69,097 | -11,076 |
| 238 | Manhattan | Upper West Side North | 79,401 | 75,425 | -3,976 |
| 65 | Brooklyn | Downtown Brooklyn/MetroTech | 79,376 | 69,394 | -9,982 |
| 72 | Brooklyn | East Flatbush/Remsen Village | 79,256 | 76,376 | -2,880 |
| 169 | Bronx | Mount Hope | 77,834 | 74,436 | -3,398 |
| 166 | Manhattan | Morningside Heights | 77,169 | 80,761 | 3,592 |
| 213 | Bronx | Soundview/Castle Hill | 76,943 | 76,244 | -699 |
| 18 | Bronx | Bedford Park | 76,004 | 71,784 | -4,220 |
| 91 | Brooklyn | Flatlands | 75,841 | 69,803 | -6,038 |
| 159 | Bronx | Melrose South | 75,537 | 77,150 | 1,613 |
| 260 | Queens | Woodside | 74,921 | 74,258 | -663 |
| 143 | Manhattan | Lincoln Square West | 74,697 | 58,822 | -15,875 |
| 223 | Queens | Steinway | 74,408 | 79,756 | 5,348 |
| 33 | Brooklyn | Brooklyn Heights | 72,927 | 71,164 | -1,763 |
| 78 | Bronx | East Tremont | 72,484 | 69,055 | -3,429 |
| 13 | Manhattan | Battery Park City | 71,516 | 60,042 | -11,474 |
| 197 | Queens | Richmond Hill | 71,231 | 66,825 | -4,406 |
| 235 | Bronx | University Heights/Morris Heights | 70,169 | 67,714 | -2,455 |
| 174 | Bronx | Norwood | 69,636 | 68,318 | -1,318 |
| 116 | Manhattan | Hamilton Heights | 68,229 | 66,145 | -2,084 |
| 177 | Brooklyn | Ocean Hill | 67,398 | 66,427 | -971 |
| 71 | Brooklyn | East Flatbush/Farragut | 66,136 | 65,820 | -316 |
| 232 | Manhattan | Two Bridges/Seward Park | 66,063 | 56,929 | -9,134 |
| 261 | Manhattan | World Trade Center | 65,702 | 57,464 | -8,238 |
| 205 | Queens | Saint Albans | 64,522 | 56,857 | -7,665 |
| 51 | Bronx | Co-Op City | 64,314 | 58,336 | -5,978 |
| 241 | Bronx | Van Cortlandt Village | 61,805 | 61,198 | -607 |
| 127 | Manhattan | Inwood | 61,232 | 61,212 | -20 |
| 242 | Bronx | Van Nest/Morris Park | 61,096 | 62,634 | 1,538 |
| 22 | Brooklyn | Bensonhurst West | 60,654 | 60,023 | -631 |
| 66 | Brooklyn | DUMBO/Vinegar Hill | 60,392 | 53,216 | -7,176 |
| 167 | Bronx | Morrisania/Melrose | 59,850 | 56,750 | -3,100 |
| 220 | Bronx | Spuyten Duyvil/Kingsbridge | 59,021 | 52,379 | -6,642 |
| 125 | Manhattan | Hudson Sq | 57,174 | 49,547 | -7,627 |
| 62 | Brooklyn | Crown Heights South | 56,095 | 56,686 | 591 |
| 259 | Bronx | Woodlawn/Wakefield | 55,962 | 43,030 | -12,932 |
| 262 | Manhattan | Yorkville East | 54,753 | 47,638 | -7,115 |
| 210 | Brooklyn | Sheepshead Bay | 54,628 | 54,562 | -66 |
| 179 | Queens | Old Astoria | 54,457 | 56,868 | 2,411 |
| 189 | Brooklyn | Prospect Heights | 54,270 | 52,946 | -1,324 |
| 157 | Queens | Maspeth | 54,207 | 54,114 | -93 |
| 47 | Bronx | Claremont/Bathgate | 53,831 | 50,660 | -3,171 |
| 56 | Queens | Corona | 53,292 | 47,537 | -5,755 |
| 208 | Bronx | Schuylerville/Edgewater Park | 53,277 | 54,844 | 1,567 |
| 119 | Bronx | Highbridge | 52,849 | 51,523 | -1,326 |
| 126 | Bronx | Hunts Point | 51,740 | 56,684 | 4,944 |
| 63 | Brooklyn | Cypress Hills | 51,487 | 50,764 | -723 |
| 258 | Queens | Woodhaven | 51,263 | 48,432 | -2,831 |
| 10 | Queens | Baisley Park | 51,007 | 44,393 | -6,614 |
| 85 | Brooklyn | Erasmus | 50,664 | 50,887 | 223 |
| 20 | Bronx | Belmont | 50,498 | 47,338 | -3,160 |
| 185 | Bronx | Pelham Parkway | 50,017 | 48,344 | -1,673 |
| 123 | Brooklyn | Homecrest | 49,658 | 51,523 | 1,865 |
| 165 | Brooklyn | Midwood | 48,723 | 48,151 | -572 |
| 191 | Queens | Queens Village | 48,702 | 39,280 | -9,422 |
| 4 | Manhattan | Alphabet City | 47,620 | 41,131 | -6,489 |
| 81 | Bronx | Eastchester | 47,390 | 42,754 | -4,636 |
| 215 | Queens | South Jamaica | 47,373 | 40,644 | -6,729 |
| 88 | Manhattan | Financial District South | 46,964 | 46,175 | -789 |
| 55 | Brooklyn | Coney Island | 46,725 | 47,972 | 1,247 |
| 21 | Brooklyn | Bensonhurst East | 46,546 | 45,613 | -933 |
| 173 | Queens | North Corona | 45,531 | 42,155 | -3,376 |
| 151 | Manhattan | Manhattan Valley | 45,107 | 39,667 | -5,440 |
| 155 | Brooklyn | Marine Park/Mill Basin | 44,605 | 46,443 | 1,838 |
| 212 | Bronx | Soundview/Bruckner | 44,562 | 43,293 | -1,269 |
| 227 | Brooklyn | Sunset Park East | 43,782 | 46,384 | 2,602 |
| 77 | Brooklyn | East New York/Pennsylvania Avenue | 42,885 | 42,610 | -275 |
| 196 | Queens | Rego Park | 42,840 | 39,544 | -3,296 |
| 146 | Queens | Long Island City/Queens Plaza | 42,277 | 43,157 | 880 |
| 136 | Bronx | Kingsbridge Heights | 41,885 | 40,264 | -1,621 |
| 45 | Manhattan | Chinatown | 41,881 | 34,917 | -6,964 |
| 182 | Bronx | Parkchester | 41,784 | 36,221 | -5,563 |
| 83 | Queens | Elmhurst/Maspeth | 41,729 | 40,718 | -1,011 |
| 149 | Brooklyn | Madison | 41,493 | 40,780 | -713 |
| 248 | Bronx | West Farms/Bronx River | 41,195 | 37,177 | -4,018 |
| 28 | Queens | Briarwood/Jamaica Hills | 41,103 | 40,112 | -991 |
| 250 | Bronx | Westchester Village/Unionport | 40,534 | 43,344 | 2,810 |
| 102 | Queens | Glendale | 39,043 | 38,737 | -306 |
| 40 | Brooklyn | Carroll Gardens | 38,066 | 38,770 | 704 |
| 32 | Bronx | Bronxdale | 37,957 | 34,454 | -3,503 |
| 70 | Queens | East Elmhurst | 37,816 | 34,630 | -3,186 |
| 121 | Queens | Hillcrest/Pomonok | 37,775 | 37,802 | 27 |
| 200 | Bronx | Riverdale/North Riverdale/Fieldston | 37,632 | 34,444 | -3,188 |
| 160 | Queens | Middle Village | 37,498 | 38,751 | 1,253 |
| 29 | Brooklyn | Brighton Beach | 36,924 | 38,708 | 1,784 |
| 134 | Queens | Kew Gardens | 36,889 | 36,216 | -673 |
| 60 | Bronx | Crotona Park East | 36,749 | 33,131 | -3,618 |
| 152 | Manhattan | Manhattanville | 36,663 | 37,346 | 683 |
| 94 | Bronx | Fordham South | 36,051 | 31,906 | -4,145 |
| 3 | Bronx | Allerton/Pelham Gardens | 36,033 | 35,250 | -783 |
| 209 | Manhattan | Seaport | 35,973 | 32,426 | -3,547 |
| 206 | Staten Island | Saint George/New Brighton | 35,691 | 36,786 | 1,095 |
| 171 | Queens | Murray Hill-Queens | 35,144 | 34,584 | -560 |
| 16 | Queens | Bayside | 35,041 | 34,578 | -463 |
| 86 | Queens | Far Rockaway | 34,952 | 29,573 | -5,379 |
| 106 | Brooklyn | Gowanus | 34,690 | 33,836 | -854 |
| 147 | Bronx | Longwood | 33,542 | 32,009 | -1,533 |
| 224 | Manhattan | Stuy Town/Peter Cooper Village | 32,244 | 27,519 | -4,725 |
| 193 | Queens | Queensbridge/Ravenswood | 32,193 | 32,109 | -84 |
| 67 | Brooklyn | Dyker Heights | 31,992 | 32,860 | 868 |
| 195 | Brooklyn | Red Hook | 31,916 | 34,689 | 2,773 |
| 139 | Queens | Laurelton | 31,720 | 27,320 | -4,400 |
| 218 | Queens | Springfield Gardens North | 31,386 | 26,064 | -5,322 |
| 203 | Queens | Rosedale | 30,948 | 22,433 | -8,515 |
| 135 | Queens | Kew Gardens Hills | 29,741 | 30,741 | 1,000 |
| 133 | Brooklyn | Kensington | 29,060 | 29,843 | 783 |
| 43 | Manhattan | Central Park | 28,104 | 36,587 | 8,483 |
| 180 | Queens | Ozone Park | 27,947 | 25,214 | -2,733 |
| 23 | Staten Island | Bloomfield/Emerson Hill | 27,125 | 30,069 | 2,944 |
| 219 | Queens | Springfield Gardens South | 26,936 | 22,328 | -4,608 |
| 117 | Queens | Hammels/Arverne | 26,603 | 23,262 | -3,341 |
| 53 | Queens | College Point | 26,084 | 26,641 | 557 |
| 108 | Brooklyn | Gravesend | 26,039 | 26,501 | 462 |
| 131 | Queens | Jamaica Estates | 25,679 | 25,564 | -115 |
| 217 | Brooklyn | South Williamsburg | 25,488 | 27,415 | 1,927 |
| 124 | Queens | Howard Beach | 24,508 | 23,885 | -623 |
| 52 | Brooklyn | Cobble Hill | 24,108 | 22,442 | -1,666 |
| 221 | Staten Island | Stapleton | 23,471 | 18,588 | -4,883 |
| 252 | Queens | Whitestone | 22,814 | 24,101 | 1,287 |
| 24 | Manhattan | Bloomingdale | 22,640 | 20,274 | -2,366 |
| 156 | Staten Island | Mariners Harbor | 22,640 | 19,200 | -3,440 |
| 192 | Queens | Queensboro Hill | 22,546 | 21,805 | -741 |
| 183 | Bronx | Pelham Bay | 21,832 | 20,075 | -1,757 |
| ... first 200 of 265 rows |  |  |  |  |  |

## Most frequent zone-to-zone routes

*Which origin-destination pairs are the most common?*

- **top_route**: East New York -> East New York
- **top_route_trips**: 60,343

![Most frequent zone-to-zone routes](charts/top_routes.png)

| pu_zone | pu_borough | do_zone | do_borough | trips | fare_median | duration_median_min | distance_median_mi |
|---|---|---|---|---|---|---|---|
| East New York | Brooklyn | East New York | Brooklyn | 60,343 | 8.68 | 7.35 | 1.27 |
| JFK Airport | Queens | Outside of NYC | N/A | 55,767 | 117 | 55 | 27.2 |
| LaGuardia Airport | Queens | Outside of NYC | N/A | 44,165 | 115 | 47.8 | 23.8 |
| Canarsie | Brooklyn | Canarsie | Brooklyn | 36,171 | 8.37 | 6.23 | 1.13 |
| Borough Park | Brooklyn | Borough Park | Brooklyn | 32,241 | 10.2 | 8.62 | 1.03 |
| Bay Ridge | Brooklyn | Bay Ridge | Brooklyn | 26,788 | 8.53 | 6.08 | 1.01 |
| Crown Heights North | Brooklyn | Crown Heights North | Brooklyn | 26,003 | 8.82 | 7.63 | 1.03 |
| Jackson Heights | Queens | Jackson Heights | Queens | 25,417 | 8.95 | 7.72 | 1.03 |
| South Ozone Park | Queens | South Ozone Park | Queens | 23,837 | 8.16 | 6.08 | 1.07 |
| Forest Hills | Queens | Forest Hills | Queens | 23,354 | 9.37 | 7.29 | 1.03 |
| Times Sq/Theatre District | Manhattan | Outside of NYC | N/A | 21,322 | 77.5 | 37.6 | 13.4 |
| Astoria | Queens | Astoria | Queens | 20,499 | 8.43 | 6.58 | 0.93 |
| Midtown Center | Manhattan | Outside of NYC | N/A | 18,928 | 103 | 45.2 | 17.8 |
| LaGuardia Airport | Queens | Times Sq/Theatre District | Manhattan | 17,631 | 80.2 | 48 | 9.45 |
| Bushwick South | Brooklyn | Bushwick South | Brooklyn | 17,623 | 9.87 | 8.15 | 1.16 |

## Driver earnings by pickup zone

*Where do drivers earn the most and the least per hour on trip?*

- **pay_per_trip_hour**: 65.8
- **driver_share_of_fare**: 0.769
- **zones_ranked**: 237
- **best_zone**: Charleston/Tottenville (Staten Island)
- **best_zone_pay_per_hour**: 80.9
- **worst_zone**: Borough Park (Brooklyn)
- **worst_zone_pay_per_hour**: 56.8

> Zones with at least 5,000 pickups. Pay per hour counts time with a rider on board only, so it overstates hourly income.

![Driver earnings by pickup zone](charts/zone_earnings.png)

| pu_zone_id | trips | pay_per_trip_hour | pay_per_mile | driver_share_of_fare | tip_rate | borough | zone | rank |
|---|---|---|---|---|---|---|---|---|
| 44 | 8,138 | 80.9 | 3.23 | 0.779 | 0.0462 | Staten Island | Charleston/Tottenville | best |
| 132 | 286,552 | 78 | 3.49 | 0.743 | 0.0552 | Queens | JFK Airport | best |
| 84 | 8,434 | 75.4 | 3.53 | 0.783 | 0.051 | Staten Island | Eltingville/Annadale/Prince's Bay | best |
| 93 | 9,611 | 74.4 | 4 | 0.734 | 0.04 | Queens | Flushing Meadows-Corona Park | best |
| 138 | 340,969 | 74 | 4.12 | 0.678 | 0.0784 | Queens | LaGuardia Airport | best |
| 64 | 11,878 | 73.3 | 3.48 | 0.799 | 0.0488 | Queens | Douglaston | best |
| 201 | 10,030 | 73 | 3.72 | 0.806 | 0.0456 | Queens | Rockaway Park | best |
| 101 | 16,386 | 72.9 | 3.44 | 0.834 | 0.0364 | Queens | Glen Oaks | best |
| 230 | 212,481 | 72.5 | 4.9 | 0.642 | 0.0664 | Manhattan | Times Sq/Theatre District | best |
| 23 | 27,125 | 72 | 3.49 | 0.823 | 0.0354 | Staten Island | Bloomfield/Emerson Hill | best |
| 177 | 67,398 | 58.5 | 4.93 | 0.896 | 0.0178 | Brooklyn | Ocean Hill | worst |
| 167 | 59,850 | 58.5 | 4.75 | 0.923 | 0.00936 | Bronx | Morrisania/Melrose | worst |
| 225 | 122,722 | 58.4 | 5.23 | 0.861 | 0.0319 | Brooklyn | Stuyvesant Heights | worst |
| 85 | 50,664 | 58.3 | 4.92 | 0.885 | 0.0218 | Brooklyn | Erasmus | worst |
| 35 | 94,559 | 58.3 | 4.9 | 0.905 | 0.00856 | Brooklyn | Brownsville | worst |
| 188 | 117,870 | 58 | 5.11 | 0.869 | 0.0287 | Brooklyn | Prospect-Lefferts Gardens | worst |
| 71 | 66,136 | 57.9 | 5.02 | 0.873 | 0.017 | Brooklyn | East Flatbush/Farragut | worst |
| 72 | 79,256 | 57.8 | 5.04 | 0.874 | 0.0122 | Brooklyn | East Flatbush/Remsen Village | worst |
| 217 | 25,488 | 57.5 | 5.59 | 0.81 | 0.0176 | Brooklyn | South Williamsburg | worst |
| 26 | 82,698 | 56.8 | 5.29 | 0.836 | 0.0202 | Brooklyn | Borough Park | worst |

## Monthly seasonality

*How do demand and fares change across the year?*

- **months**: 12
- **peak_month**: 2026-10
- **peak_demand_index**: 1.04
- **low_month**: 2026-08
- **low_demand_index**: 0.948
- **fare_mean_low_month**: 2026-01
- **fare_mean_low**: 26.2
- **fare_mean_high_month**: 2026-05
- **fare_mean_high**: 29.4

![Monthly seasonality](charts/monthly_trend.png)

| month | trips | days | fare_mean | distance_mean_mi | trips_per_day | demand_index |
|---|---|---|---|---|---|---|
| 2025-11 | 14,891,283 | 30 | 27.5 | 5.02 | 496,376 | 0.986 |
| 2025-12 | 15,965,542 | 31 | 28.6 | 4.93 | 515,017 | 1.02 |
| 2026-01 | 15,181,247 | 31 | 26.2 | 4.69 | 489,718 | 0.973 |
| 2026-02 | 14,158,361 | 28 | 27.5 | 4.82 | 505,656 | 1 |
| 2026-03 | 15,943,302 | 31 | 28.1 | 4.9 | 514,300 | 1.02 |
| 2026-04 | 15,368,049 | 30 | 27.6 | 4.94 | 512,268 | 1.02 |
| 2026-05 | 15,338,464 | 31 | 29.4 | 5 | 494,789 | 0.983 |
| 2026-06 | 15,242,420 | 30 | 29.4 | 5.06 | 508,081 | 1.01 |
| 2026-07 | 15,205,053 | 31 | 27.8 | 5.01 | 490,486 | 0.974 |
| 2026-08 | 14,793,567 | 31 | 27.4 | 5.09 | 477,212 | 0.948 |
| 2026-09 | 15,404,365 | 30 | 28.9 | 5.05 | 513,479 | 1.02 |
| 2026-10 | 16,263,885 | 31 | 29.4 | 4.96 | 524,641 | 1.04 |

## Not answerable from this source

- **Passengers per trip** - Uber (NYC) does not record: passengers.
- **Company comparison** - only one company in this source (use --source fhvhv to compare).
- **Cancellations** - TLC trip files contain completed trips only; cancelled requests never appear. Instead: rider wait time by hour (wait_time) shows when the dispatch system is strained.
- **Best and worst drivers** - Records are de-identified: there is no driver or vehicle identifier. Instead: earnings by pickup zone (zone_earnings) and by company (provider_comparison).
- **Best and worst riders** - Records are de-identified: there is no rider identifier. Instead: tip rate and fare distribution (fare_summary, fare_distribution).

