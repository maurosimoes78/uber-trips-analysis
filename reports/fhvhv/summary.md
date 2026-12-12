# Uber + Lyft (NYC) - 2026-10

22,699,160 trips analysed out of 22,711,570 records.

## Cleaning

| step | rule | rows removed |
|---|---|---:|
| derive | add duration, wait time, hour, weekday and date | 0 |
| within_period | pickup in [2026-10-01, 2026-11-01) | 0 |
| duration | 1 < duration_min <= 240 min | 2,756 |
| distance | 0 < distance_mi <= 100 mi | 4,723 |
| fare | 0 < fare <= 500 USD | 4,779 |
| plausible_speed | average speed <= 80 mph | 152 |

## Trips by hour of day

*At what time of day are there more trips?*

- **peak_hour**: 18
- **peak_trips_per_day**: 43,214
- **quietest_hour**: 3
- **quietest_trips_per_day**: 10,718

![Trips by hour of day](charts/trips_by_hour.png)

| hour | trips | trips_per_day | share |
|---|---|---|---|
| 0 | 796,295 | 25,687 | 0.0351 |
| 1 | 559,331 | 18,043 | 0.0246 |
| 2 | 410,612 | 13,246 | 0.0181 |
| 3 | 332,255 | 10,718 | 0.0146 |
| 4 | 354,860 | 11,447 | 0.0156 |
| 5 | 422,868 | 13,641 | 0.0186 |
| 6 | 643,653 | 20,763 | 0.0284 |
| 7 | 978,987 | 31,580 | 0.0431 |
| 8 | 1,185,067 | 38,228 | 0.0522 |
| 9 | 1,086,629 | 35,053 | 0.0479 |
| 10 | 983,631 | 31,730 | 0.0433 |
| 11 | 948,451 | 30,595 | 0.0418 |
| 12 | 962,279 | 31,041 | 0.0424 |
| 13 | 1,001,678 | 32,312 | 0.0441 |
| 14 | 1,097,184 | 35,393 | 0.0483 |
| 15 | 1,117,534 | 36,049 | 0.0492 |
| 16 | 1,156,817 | 37,317 | 0.051 |
| 17 | 1,274,858 | 41,124 | 0.0562 |
| 18 | 1,339,633 | 43,214 | 0.059 |
| 19 | 1,331,782 | 42,961 | 0.0587 |
| 20 | 1,255,326 | 40,494 | 0.0553 |
| 21 | 1,210,581 | 39,051 | 0.0533 |
| 22 | 1,185,675 | 38,248 | 0.0522 |
| 23 | 1,063,174 | 34,296 | 0.0468 |

## Average trips by weekday and hour

*Which weekday/hour slots are the busiest?*

- **busiest_slot**: Sat 19:00
- **busiest_slot_avg_trips**: 51,760
- **busiest_weekday**: Sat
- **quietest_weekday**: Mon

![Average trips by weekday and hour](charts/weekday_hour.png)

| weekday | days | hour | trips | avg_trips | day |
|---|---|---|---|---|---|
| 0 | 4 | 0 | 70,466 | 17,616 | Mon |
| 0 | 4 | 1 | 40,016 | 10,004 | Mon |
| 0 | 4 | 2 | 26,099 | 6,525 | Mon |
| 0 | 4 | 3 | 23,922 | 5,980 | Mon |
| 0 | 4 | 4 | 35,192 | 8,798 | Mon |
| 0 | 4 | 5 | 52,900 | 13,225 | Mon |
| 0 | 4 | 6 | 84,482 | 21,120 | Mon |
| 0 | 4 | 7 | 127,645 | 31,911 | Mon |
| 0 | 4 | 8 | 157,490 | 39,372 | Mon |
| 0 | 4 | 9 | 134,629 | 33,657 | Mon |
| 0 | 4 | 10 | 112,766 | 28,192 | Mon |
| 0 | 4 | 11 | 104,330 | 26,082 | Mon |
| 0 | 4 | 12 | 104,058 | 26,014 | Mon |
| 0 | 4 | 13 | 109,897 | 27,474 | Mon |
| 0 | 4 | 14 | 122,453 | 30,613 | Mon |
| 0 | 4 | 15 | 126,321 | 31,580 | Mon |
| 0 | 4 | 16 | 128,262 | 32,066 | Mon |
| 0 | 4 | 17 | 140,118 | 35,030 | Mon |
| 0 | 4 | 18 | 142,674 | 35,668 | Mon |
| 0 | 4 | 19 | 133,904 | 33,476 | Mon |
| 0 | 4 | 20 | 124,757 | 31,189 | Mon |
| 0 | 4 | 21 | 119,224 | 29,806 | Mon |
| 0 | 4 | 22 | 107,771 | 26,943 | Mon |
| 0 | 4 | 23 | 87,626 | 21,906 | Mon |
| 1 | 4 | 0 | 57,113 | 14,278 | Tue |
| 1 | 4 | 1 | 31,730 | 7,932 | Tue |
| 1 | 4 | 2 | 21,035 | 5,259 | Tue |
| 1 | 4 | 3 | 19,331 | 4,833 | Tue |
| 1 | 4 | 4 | 30,271 | 7,568 | Tue |
| 1 | 4 | 5 | 51,200 | 12,800 | Tue |
| 1 | 4 | 6 | 88,128 | 22,032 | Tue |
| 1 | 4 | 7 | 143,186 | 35,796 | Tue |
| 1 | 4 | 8 | 171,111 | 42,778 | Tue |
| 1 | 4 | 9 | 142,380 | 35,595 | Tue |
| 1 | 4 | 10 | 116,941 | 29,235 | Tue |
| 1 | 4 | 11 | 106,279 | 26,570 | Tue |
| 1 | 4 | 12 | 104,907 | 26,227 | Tue |
| 1 | 4 | 13 | 111,707 | 27,927 | Tue |
| 1 | 4 | 14 | 125,755 | 31,439 | Tue |
| 1 | 4 | 15 | 128,277 | 32,069 | Tue |
| 1 | 4 | 16 | 131,330 | 32,832 | Tue |
| 1 | 4 | 17 | 150,695 | 37,674 | Tue |
| 1 | 4 | 18 | 156,009 | 39,002 | Tue |
| 1 | 4 | 19 | 148,687 | 37,172 | Tue |
| 1 | 4 | 20 | 141,308 | 35,327 | Tue |
| 1 | 4 | 21 | 134,428 | 33,607 | Tue |
| 1 | 4 | 22 | 126,315 | 31,579 | Tue |
| 1 | 4 | 23 | 99,404 | 24,851 | Tue |
| 2 | 4 | 0 | 64,795 | 16,199 | Wed |
| 2 | 4 | 1 | 36,736 | 9,184 | Wed |
| 2 | 4 | 2 | 24,177 | 6,044 | Wed |
| 2 | 4 | 3 | 21,492 | 5,373 | Wed |
| 2 | 4 | 4 | 32,077 | 8,019 | Wed |
| 2 | 4 | 5 | 52,355 | 13,089 | Wed |
| 2 | 4 | 6 | 90,286 | 22,572 | Wed |
| 2 | 4 | 7 | 147,934 | 36,984 | Wed |
| 2 | 4 | 8 | 178,352 | 44,588 | Wed |
| 2 | 4 | 9 | 149,357 | 37,339 | Wed |
| 2 | 4 | 10 | 122,811 | 30,703 | Wed |
| 2 | 4 | 11 | 112,458 | 28,114 | Wed |
| 2 | 4 | 12 | 118,396 | 29,599 | Wed |
| 2 | 4 | 13 | 119,622 | 29,906 | Wed |
| 2 | 4 | 14 | 134,320 | 33,580 | Wed |
| 2 | 4 | 15 | 136,007 | 34,002 | Wed |
| 2 | 4 | 16 | 141,378 | 35,344 | Wed |
| 2 | 4 | 17 | 161,672 | 40,418 | Wed |
| 2 | 4 | 18 | 168,533 | 42,133 | Wed |
| 2 | 4 | 19 | 162,438 | 40,610 | Wed |
| 2 | 4 | 20 | 154,440 | 38,610 | Wed |
| 2 | 4 | 21 | 148,402 | 37,100 | Wed |
| 2 | 4 | 22 | 137,442 | 34,360 | Wed |
| 2 | 4 | 23 | 114,929 | 28,732 | Wed |
| 3 | 5 | 0 | 96,200 | 19,240 | Thu |
| 3 | 5 | 1 | 55,591 | 11,118 | Thu |
| 3 | 5 | 2 | 36,483 | 7,297 | Thu |
| 3 | 5 | 3 | 31,656 | 6,331 | Thu |
| 3 | 5 | 4 | 45,437 | 9,087 | Thu |
| 3 | 5 | 5 | 69,745 | 13,949 | Thu |
| 3 | 5 | 6 | 117,078 | 23,416 | Thu |
| 3 | 5 | 7 | 186,986 | 37,397 | Thu |
| 3 | 5 | 8 | 225,416 | 45,083 | Thu |
| 3 | 5 | 9 | 194,763 | 38,953 | Thu |
| 3 | 5 | 10 | 160,618 | 32,124 | Thu |
| 3 | 5 | 11 | 147,270 | 29,454 | Thu |
| 3 | 5 | 12 | 146,697 | 29,339 | Thu |
| 3 | 5 | 13 | 156,170 | 31,234 | Thu |
| 3 | 5 | 14 | 176,945 | 35,389 | Thu |
| 3 | 5 | 15 | 178,171 | 35,634 | Thu |
| 3 | 5 | 16 | 186,951 | 37,390 | Thu |
| 3 | 5 | 17 | 212,043 | 42,409 | Thu |
| 3 | 5 | 18 | 222,132 | 44,426 | Thu |
| 3 | 5 | 19 | 217,073 | 43,415 | Thu |
| 3 | 5 | 20 | 204,611 | 40,922 | Thu |
| 3 | 5 | 21 | 199,891 | 39,978 | Thu |
| 3 | 5 | 22 | 193,508 | 38,702 | Thu |
| 3 | 5 | 23 | 169,219 | 33,844 | Thu |
| 4 | 5 | 0 | 124,422 | 24,884 | Fri |
| 4 | 5 | 1 | 81,564 | 16,313 | Fri |
| 4 | 5 | 2 | 54,745 | 10,949 | Fri |
| 4 | 5 | 3 | 43,576 | 8,715 | Fri |
| 4 | 5 | 4 | 54,089 | 10,818 | Fri |
| 4 | 5 | 5 | 72,820 | 14,564 | Fri |
| 4 | 5 | 6 | 117,368 | 23,474 | Fri |
| 4 | 5 | 7 | 185,287 | 37,057 | Fri |
| 4 | 5 | 8 | 224,822 | 44,964 | Fri |
| 4 | 5 | 9 | 188,927 | 37,785 | Fri |
| 4 | 5 | 10 | 161,981 | 32,396 | Fri |
| 4 | 5 | 11 | 157,220 | 31,444 | Fri |
| 4 | 5 | 12 | 161,766 | 32,353 | Fri |
| 4 | 5 | 13 | 169,992 | 33,998 | Fri |
| 4 | 5 | 14 | 190,077 | 38,015 | Fri |
| 4 | 5 | 15 | 189,286 | 37,857 | Fri |
| 4 | 5 | 16 | 199,420 | 39,884 | Fri |
| 4 | 5 | 17 | 226,814 | 45,363 | Fri |
| 4 | 5 | 18 | 247,691 | 49,538 | Fri |
| 4 | 5 | 19 | 257,986 | 51,597 | Fri |
| 4 | 5 | 20 | 237,491 | 47,498 | Fri |
| 4 | 5 | 21 | 231,962 | 46,392 | Fri |
| 4 | 5 | 22 | 243,495 | 48,699 | Fri |
| 4 | 5 | 23 | 238,192 | 47,638 | Fri |
| 5 | 5 | 0 | 208,437 | 41,687 | Sat |
| 5 | 5 | 1 | 170,610 | 34,122 | Sat |
| 5 | 5 | 2 | 135,839 | 27,168 | Sat |
| 5 | 5 | 3 | 105,129 | 21,026 | Sat |
| 5 | 5 | 4 | 86,942 | 17,388 | Sat |
| 5 | 5 | 5 | 69,440 | 13,888 | Sat |
| 5 | 5 | 6 | 84,056 | 16,811 | Sat |
| 5 | 5 | 7 | 109,426 | 21,885 | Sat |
| 5 | 5 | 8 | 135,389 | 27,078 | Sat |
| 5 | 5 | 9 | 160,423 | 32,085 | Sat |
| 5 | 5 | 10 | 172,038 | 34,408 | Sat |
| 5 | 5 | 11 | 178,526 | 35,705 | Sat |
| 5 | 5 | 12 | 181,968 | 36,394 | Sat |
| 5 | 5 | 13 | 186,125 | 37,225 | Sat |
| 5 | 5 | 14 | 197,137 | 39,427 | Sat |
| 5 | 5 | 15 | 206,622 | 41,324 | Sat |
| 5 | 5 | 16 | 215,330 | 43,066 | Sat |
| 5 | 5 | 17 | 226,922 | 45,384 | Sat |
| 5 | 5 | 18 | 244,421 | 48,884 | Sat |
| 5 | 5 | 19 | 258,800 | 51,760 | Sat |
| 5 | 5 | 20 | 252,440 | 50,488 | Sat |
| 5 | 5 | 21 | 247,196 | 49,439 | Sat |
| 5 | 5 | 22 | 257,408 | 51,482 | Sat |
| 5 | 5 | 23 | 252,625 | 50,525 | Sat |
| 6 | 4 | 0 | 174,862 | 43,716 | Sun |
| 6 | 4 | 1 | 143,084 | 35,771 | Sun |
| 6 | 4 | 2 | 112,234 | 28,058 | Sun |
| 6 | 4 | 3 | 87,149 | 21,787 | Sun |
| 6 | 4 | 4 | 70,852 | 17,713 | Sun |
| 6 | 4 | 5 | 54,408 | 13,602 | Sun |
| 6 | 4 | 6 | 62,255 | 15,564 | Sun |
| 6 | 4 | 7 | 78,523 | 19,631 | Sun |
| 6 | 4 | 8 | 92,487 | 23,122 | Sun |
| 6 | 4 | 9 | 116,150 | 29,038 | Sun |
| 6 | 4 | 10 | 136,476 | 34,119 | Sun |
| 6 | 4 | 11 | 142,368 | 35,592 | Sun |
| 6 | 4 | 12 | 144,487 | 36,122 | Sun |
| 6 | 4 | 13 | 148,165 | 37,041 | Sun |
| 6 | 4 | 14 | 150,497 | 37,624 | Sun |
| 6 | 4 | 15 | 152,850 | 38,212 | Sun |
| 6 | 4 | 16 | 154,146 | 38,536 | Sun |
| 6 | 4 | 17 | 156,594 | 39,148 | Sun |
| 6 | 4 | 18 | 158,173 | 39,543 | Sun |
| 6 | 4 | 19 | 152,894 | 38,224 | Sun |
| 6 | 4 | 20 | 140,279 | 35,070 | Sun |
| 6 | 4 | 21 | 129,478 | 32,370 | Sun |
| 6 | 4 | 22 | 119,736 | 29,934 | Sun |
| 6 | 4 | 23 | 101,179 | 25,295 | Sun |

## Trips per day

*How does demand move across the days of the month?*

- **mean_daily_trips**: 732,231
- **busiest_day**: 2026-10-31
- **busiest_day_trips**: 959,575
- **quietest_day**: 2026-10-12
- **quietest_day_trips**: 576,724

![Trips per day](charts/daily_trips.png)

| date | trips | fare_revenue | weekday | day |
|---|---|---|---|---|
| 2026-10-01 | 724,221 | 21,587,160 | 3 | Thu |
| 2026-10-02 | 793,063 | 22,572,497 | 4 | Fri |
| 2026-10-03 | 831,111 | 22,584,892 | 5 | Sat |
| 2026-10-04 | 729,634 | 20,543,574 | 6 | Sun |
| 2026-10-05 | 597,900 | 17,613,998 | 0 | Mon |
| 2026-10-06 | 628,951 | 18,699,587 | 1 | Tue |
| 2026-10-07 | 663,701 | 20,004,360 | 2 | Wed |
| 2026-10-08 | 704,491 | 22,172,779 | 3 | Thu |
| 2026-10-09 | 761,382 | 22,340,387 | 4 | Fri |
| 2026-10-10 | 811,655 | 22,375,976 | 5 | Sat |
| 2026-10-11 | 791,824 | 22,208,710 | 6 | Sun |
| 2026-10-12 | 576,724 | 15,921,065 | 0 | Mon |
| 2026-10-13 | 616,566 | 18,548,603 | 1 | Tue |
| 2026-10-14 | 673,196 | 19,930,907 | 2 | Wed |
| 2026-10-15 | 713,342 | 22,352,847 | 3 | Thu |
| 2026-10-16 | 810,718 | 22,753,921 | 4 | Fri |
| 2026-10-17 | 876,155 | 22,858,904 | 5 | Sat |
| 2026-10-18 | 730,399 | 20,398,250 | 6 | Sun |
| 2026-10-19 | 624,807 | 17,808,333 | 0 | Mon |
| 2026-10-20 | 644,919 | 19,103,853 | 1 | Tue |
| 2026-10-21 | 694,599 | 20,563,379 | 2 | Wed |
| 2026-10-22 | 737,673 | 22,332,270 | 3 | Thu |
| 2026-10-23 | 813,529 | 22,547,022 | 4 | Fri |
| 2026-10-24 | 864,753 | 23,195,505 | 5 | Sat |
| 2026-10-25 | 727,469 | 20,717,669 | 6 | Sun |
| 2026-10-26 | 617,571 | 17,532,349 | 0 | Mon |
| 2026-10-27 | 647,091 | 18,791,838 | 1 | Tue |
| 2026-10-28 | 698,913 | 20,170,693 | 2 | Wed |
| 2026-10-29 | 750,927 | 22,561,680 | 3 | Thu |
| 2026-10-30 | 882,301 | 24,518,586 | 4 | Fri |
| 2026-10-31 | 959,575 | 27,428,998 | 5 | Sat |

## Fare summary

*What is the average cost of a trip?*

- **trips**: 22,699,160
- **fare_mean**: 28.8
- **fare_median**: 20.5
- **fare_p10**: 8.54
- **fare_p90**: 58.2
- **total_mean**: 36
- **tip_mean**: 1.35
- **tipped_share**: 0.195
- **tip_rate**: 0.047
- **fare_per_mile**: 5.83
- **fare_per_minute**: 1.41
- **distance_mean_mi**: 4.94
- **duration_mean_min**: 20.4

> Fare is the base passenger fare, before tolls, taxes, surcharges and tips.

| trips | fare_mean | fare_median | fare_p10 | fare_p90 | total_mean | tip_mean | tipped_share | tip_rate | fare_per_mile | fare_per_minute | distance_mean_mi | duration_mean_min |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 22,699,160 | 28.8 | 20.5 | 8.54 | 58.2 | 36 | 1.35 | 0.195 | 0.047 | 5.83 | 1.41 | 4.94 | 20.4 |

## Fare distribution

*How are fares distributed?*

- **modal_bin**: $10-12
- **share_above_upper**: 0.0148
- **upper_usd**: 120

![Fare distribution](charts/fare_distribution.png)

| bin_start | trips | share |
|---|---|---|
| 0 | 494 | 2.18e-05 |
| 2 | 22,901 | 0.00101 |
| 4 | 466,186 | 0.0205 |
| 6 | 1,255,975 | 0.0553 |
| 8 | 1,744,410 | 0.0768 |
| 10 | 1,767,074 | 0.0778 |
| 12 | 1,603,073 | 0.0706 |
| 14 | 1,461,159 | 0.0644 |
| 16 | 1,521,347 | 0.067 |
| 18 | 1,214,669 | 0.0535 |
| 20 | 1,129,675 | 0.0498 |
| 22 | 1,049,325 | 0.0462 |
| 24 | 878,045 | 0.0387 |
| 26 | 824,076 | 0.0363 |
| 28 | 712,310 | 0.0314 |
| 30 | 628,516 | 0.0277 |
| 32 | 556,684 | 0.0245 |
| 34 | 507,616 | 0.0224 |
| 36 | 432,355 | 0.019 |
| 38 | 394,476 | 0.0174 |
| 40 | 356,655 | 0.0157 |
| 42 | 319,561 | 0.0141 |
| 44 | 290,908 | 0.0128 |
| 46 | 267,659 | 0.0118 |
| 48 | 240,645 | 0.0106 |
| 50 | 219,419 | 0.00967 |
| 52 | 199,795 | 0.0088 |
| 54 | 182,632 | 0.00805 |
| 56 | 167,023 | 0.00736 |
| 58 | 153,262 | 0.00675 |
| 60 | 138,701 | 0.00611 |
| 62 | 128,226 | 0.00565 |
| 64 | 122,306 | 0.00539 |
| 66 | 111,561 | 0.00491 |
| 68 | 104,603 | 0.00461 |
| 70 | 97,093 | 0.00428 |
| 72 | 90,829 | 0.004 |
| 74 | 85,600 | 0.00377 |
| 76 | 77,868 | 0.00343 |
| 78 | 71,235 | 0.00314 |
| 80 | 65,060 | 0.00287 |
| 82 | 64,948 | 0.00286 |
| 84 | 57,303 | 0.00252 |
| 86 | 54,861 | 0.00242 |
| 88 | 48,598 | 0.00214 |
| 90 | 48,620 | 0.00214 |
| 92 | 43,845 | 0.00193 |
| 94 | 43,842 | 0.00193 |
| 96 | 38,767 | 0.00171 |
| 98 | 36,640 | 0.00161 |
| 100 | 35,903 | 0.00158 |
| 102 | 32,530 | 0.00143 |
| 104 | 30,734 | 0.00135 |
| 106 | 28,220 | 0.00124 |
| 108 | 26,906 | 0.00119 |
| 110 | 24,733 | 0.00109 |
| 112 | 23,837 | 0.00105 |
| 114 | 21,971 | 0.000968 |
| 116 | 20,565 | 0.000906 |
| 118 | 355,330 | 0.0157 |

## Fare by trip distance

*How does the fare grow with trip distance (mi)?*

- **pearson_r**: 0.845
- **share_outside_bins**: 0.0075

![Fare by trip distance](charts/fare_by_distance.png)

| trips | measure_median | fare_p25 | fare_median | fare_p75 | lo | hi |
|---|---|---|---|---|---|---|
| 2,623,399 | 0.77 | 6.8 | 8.22 | 11 | 0 | 1 |
| 5,620,220 | 1.45 | 9.85 | 12.6 | 16.6 | 1 | 2 |
| 3,469,056 | 2.44 | 14.3 | 17.4 | 22.5 | 2 | 3 |
| 2,326,115 | 3.45 | 17.8 | 21.8 | 27.6 | 3 | 4 |
| 1,652,186 | 4.46 | 20.6 | 25.6 | 32.3 | 4 | 5 |
| 1,215,316 | 5.46 | 23 | 28.8 | 36.8 | 5 | 6 |
| 1,670,462 | 6.89 | 26.7 | 33.3 | 42.8 | 6 | 8 |
| 1,214,143 | 8.96 | 32.9 | 41.7 | 54.6 | 8 | 10 |
| 843,092 | 10.8 | 38.7 | 48.6 | 62.2 | 10 | 12 |
| 685,406 | 13.3 | 44.3 | 55 | 69.6 | 12 | 15 |
| 836,399 | 17.3 | 59.3 | 74.8 | 95.5 | 15 | 20 |
| 247,861 | 21.8 | 71.1 | 87.5 | 109 | 20 | 25 |
| 125,404 | 27.2 | 85.8 | 105 | 131 | 25 | 30 |

## Fare by trip duration

*How does the fare grow with trip duration (min)?*

- **pearson_r**: 0.819
- **share_outside_bins**: 0.0033

![Fare by trip duration](charts/fare_by_duration.png)

| trips | measure_median | fare_p25 | fare_median | fare_p75 | lo | hi |
|---|---|---|---|---|---|---|
| 1,154,454 | 4.02 | 6.25 | 7.21 | 8.94 | 0 | 5 |
| 4,577,896 | 7.65 | 8.29 | 10.3 | 12.9 | 5 | 10 |
| 4,520,440 | 12.4 | 12.7 | 15.5 | 19.4 | 10 | 15 |
| 3,537,199 | 17.3 | 17.3 | 21.3 | 26.5 | 15 | 20 |
| 2,594,852 | 22.3 | 22.2 | 27.3 | 34.5 | 20 | 25 |
| 1,856,136 | 27.3 | 27 | 33.6 | 43.4 | 25 | 30 |
| 2,233,722 | 34.1 | 33.9 | 43.1 | 56.7 | 30 | 40 |
| 1,108,069 | 44.1 | 45 | 58.1 | 76.4 | 40 | 50 |
| 553,794 | 54.1 | 56.7 | 73.5 | 95.8 | 50 | 60 |
| 360,592 | 65.6 | 70.8 | 90.7 | 118 | 60 | 75 |
| 127,914 | 80.6 | 87.9 | 110 | 145 | 75 | 90 |

## Linear fare model

*How much does each extra mile and minute add to the fare?*

- **base_usd**: 2.01
- **per_mile_usd**: 2.42
- **per_minute_usd**: 0.725
- **r_squared**: 0.776

| term | coefficient |
|---|---|
| base | 2.01 |
| per_mile | 2.42 |
| per_minute | 0.725 |

## Rider wait time (request to pickup)

*How long do riders wait for a car, and when is it worst?*

- **wait_median_min**: 4.63
- **wait_p90_min**: 10.3
- **worst_hour**: 7
- **worst_hour_median_min**: 5.82
- **excluded_share**: 0.0118

> Waits outside 0-60 min (scheduled rides) or missing are excluded.

![Rider wait time (request to pickup)](charts/wait_time.png)

| request_hour | wait_median_min | wait_p90_min | trips |
|---|---|---|---|
| 0 | 4.82 | 10.8 | 756,089 |
| 1 | 4.57 | 10.1 | 542,364 |
| 2 | 4.75 | 10.4 | 397,993 |
| 3 | 5.18 | 11.6 | 328,070 |
| 4 | 5.37 | 11.7 | 336,120 |
| 5 | 5.17 | 11.3 | 422,503 |
| 6 | 5.67 | 12.2 | 664,146 |
| 7 | 5.82 | 12.5 | 994,507 |
| 8 | 4.88 | 10.2 | 1,132,987 |
| 9 | 4.1 | 8.62 | 1,044,504 |
| 10 | 3.9 | 8.32 | 957,803 |
| 11 | 3.95 | 8.48 | 936,652 |
| 12 | 4.13 | 8.97 | 951,544 |
| 13 | 4.38 | 9.57 | 998,773 |
| 14 | 4.47 | 9.9 | 1,092,424 |
| 15 | 4.4 | 9.78 | 1,106,506 |
| 16 | 4.4 | 9.7 | 1,156,964 |
| 17 | 4.5 | 9.85 | 1,277,012 |
| 18 | 4.78 | 10.3 | 1,341,960 |
| 19 | 4.65 | 10.1 | 1,315,759 |
| 20 | 4.42 | 10 | 1,241,620 |
| 21 | 4.57 | 10.6 | 1,216,644 |
| 22 | 5.03 | 11.5 | 1,184,059 |
| 23 | 5.25 | 12 | 1,035,432 |

## Origin-destination share by borough

*Between which boroughs do people travel?*

- **intra_borough_share**: 0.707
- **outside_or_unknown_share**: 0.048
- **top_flow**: Manhattan -> Manhattan
- **top_flow_share**: 0.243

![Origin-destination share by borough](charts/borough_flows.png)

| pu_borough | do_borough | trips | share |
|---|---|---|---|
| Manhattan | Manhattan | 5,509,029 | 0.243 |
| Brooklyn | Brooklyn | 4,696,476 | 0.207 |
| Queens | Queens | 3,309,703 | 0.146 |
| Bronx | Bronx | 2,208,983 | 0.0973 |
| Manhattan | Queens | 851,867 | 0.0375 |
| Manhattan | Brooklyn | 717,948 | 0.0316 |
| Queens | Manhattan | 707,195 | 0.0312 |
| Brooklyn | Manhattan | 641,396 | 0.0283 |
| Brooklyn | Queens | 641,386 | 0.0283 |
| Queens | Brooklyn | 588,285 | 0.0259 |
| Manhattan | N/A | 525,074 | 0.0231 |
| Manhattan | Bronx | 464,304 | 0.0205 |
| Bronx | Manhattan | 442,527 | 0.0195 |
| Staten Island | Staten Island | 321,457 | 0.0142 |
| Queens | N/A | 312,406 | 0.0138 |
| Bronx | N/A | 170,085 | 0.00749 |
| Manhattan | EWR | 148,137 | 0.00653 |
| Bronx | Queens | 96,692 | 0.00426 |
| Queens | Bronx | 92,165 | 0.00406 |
| Brooklyn | N/A | 70,937 | 0.00313 |
| Brooklyn | Bronx | 34,645 | 0.00153 |
| Bronx | Brooklyn | 32,776 | 0.00144 |
| Staten Island | Brooklyn | 24,237 | 0.00107 |
| Brooklyn | Staten Island | 20,635 | 0.000909 |
| Brooklyn | EWR | 20,453 | 0.000901 |
| Manhattan | Staten Island | 11,229 | 0.000495 |
| Staten Island | N/A | 8,634 | 0.00038 |
| Staten Island | Manhattan | 8,361 | 0.000368 |
| Staten Island | EWR | 4,931 | 0.000217 |
| Queens | EWR | 4,480 | 0.000197 |
| Staten Island | Queens | 4,037 | 0.000178 |
| Queens | Staten Island | 3,774 | 0.000166 |
| Bronx | EWR | 1,554 | 6.85e-05 |
| N/A | Queens | 732 | 3.22e-05 |
| Staten Island | Bronx | 724 | 3.19e-05 |
| Bronx | Staten Island | 636 | 2.8e-05 |
| N/A | N/A | 491 | 2.16e-05 |
| N/A | Bronx | 223 | 9.82e-06 |
| Manhattan | Unknown | 184 | 8.11e-06 |
| Brooklyn | Unknown | 104 | 4.58e-06 |
| Queens | Unknown | 88 | 3.88e-06 |
| N/A | Manhattan | 70 | 3.08e-06 |
| N/A | Brooklyn | 61 | 2.69e-06 |
| Bronx | Unknown | 35 | 1.54e-06 |
| Staten Island | Unknown | 8 | 3.52e-07 |
| EWR | EWR | 2 | 8.81e-08 |
| N/A | Staten Island | 2 | 8.81e-08 |
| N/A | EWR | 1 | 4.41e-08 |
| EWR | N/A | 1 | 4.41e-08 |

## Pickups and drop-offs by taxi zone

*Which zones generate and attract the most trips?*

- **top_pickup_zone**: LaGuardia Airport (Queens)
- **top_pickup_trips**: 467,740
- **top_dropoff_zone**: LaGuardia Airport (Queens)
- **top_dropoff_trips**: 494,016
- **dropoffs_outside_or_unknown_share**: 0.0479

![Pickups and drop-offs by taxi zone](charts/zone_activity.png)

| zone_id | borough | zone | pickups | dropoffs | net_inflow |
|---|---|---|---|---|---|
| 138 | Queens | LaGuardia Airport | 467,740 | 494,016 | 26,276 |
| 132 | Queens | JFK Airport | 382,669 | 435,079 | 52,410 |
| 61 | Brooklyn | Crown Heights North | 285,742 | 299,190 | 13,448 |
| 79 | Manhattan | East Village | 271,183 | 222,128 | -49,055 |
| 161 | Manhattan | Midtown Center | 270,572 | 213,103 | -57,469 |
| 230 | Manhattan | Times Sq/Theatre District | 268,273 | 213,564 | -54,709 |
| 76 | Brooklyn | East New York | 255,364 | 254,661 | -703 |
| 37 | Brooklyn | Bushwick South | 255,173 | 256,493 | 1,320 |
| 246 | Manhattan | West Chelsea/Hudson Yards | 243,330 | 224,798 | -18,532 |
| 231 | Manhattan | TriBeCa/Civic Center | 241,722 | 203,270 | -38,452 |
| 68 | Manhattan | East Chelsea | 230,280 | 220,599 | -9,681 |
| 255 | Brooklyn | Williamsburg (North Side) | 230,035 | 211,212 | -18,823 |
| 112 | Brooklyn | Greenpoint | 229,264 | 226,349 | -2,915 |
| 148 | Manhattan | Lower East Side | 227,207 | 169,710 | -57,497 |
| 234 | Manhattan | Union Sq | 220,554 | 187,410 | -33,144 |
| 181 | Brooklyn | Park Slope | 216,370 | 218,457 | 2,087 |
| 164 | Manhattan | Midtown South | 216,289 | 172,357 | -43,932 |
| 7 | Queens | Astoria | 212,382 | 210,072 | -2,310 |
| 145 | Queens | Long Island City/Hunters Point | 207,865 | 197,406 | -10,459 |
| 48 | Manhattan | Clinton East | 198,306 | 152,473 | -45,833 |
| 256 | Brooklyn | Williamsburg (South Side) | 197,364 | 181,477 | -15,887 |
| 249 | Manhattan | West Village | 196,480 | 168,536 | -27,944 |
| 42 | Manhattan | Central Harlem North | 187,670 | 170,216 | -17,454 |
| 130 | Queens | Jamaica | 186,470 | 186,720 | 250 |
| 237 | Manhattan | Upper East Side South | 186,399 | 174,194 | -12,205 |
| 80 | Brooklyn | East Williamsburg | 184,975 | 180,320 | -4,655 |
| 170 | Manhattan | Murray Hill | 184,763 | 174,101 | -10,662 |
| 36 | Brooklyn | Bushwick North | 184,599 | 181,431 | -3,168 |
| 129 | Queens | Jackson Heights | 183,635 | 166,958 | -16,677 |
| 163 | Manhattan | Midtown North | 179,897 | 149,105 | -30,792 |
| 17 | Brooklyn | Bedford | 179,514 | 181,612 | 2,098 |
| 162 | Manhattan | Midtown East | 179,029 | 171,472 | -7,557 |
| 89 | Brooklyn | Flatbush/Ditmas Park | 178,362 | 183,626 | 5,264 |
| 225 | Brooklyn | Stuyvesant Heights | 177,042 | 184,032 | 6,990 |
| 82 | Queens | Elmhurst | 174,846 | 171,452 | -3,394 |
| 188 | Brooklyn | Prospect-Lefferts Gardens | 166,879 | 173,707 | 6,828 |
| 95 | Queens | Forest Hills | 165,993 | 167,972 | 1,979 |
| 244 | Manhattan | Washington Heights South | 165,092 | 158,011 | -7,081 |
| 39 | Brooklyn | Canarsie | 162,990 | 156,931 | -6,059 |
| 97 | Brooklyn | Fort Greene | 160,232 | 145,017 | -15,215 |
| 74 | Manhattan | East Harlem North | 157,413 | 149,321 | -8,092 |
| 144 | Manhattan | Little Italy/NoLiTa | 156,793 | 126,667 | -30,126 |
| 168 | Bronx | Mott Haven/Port Morris | 155,938 | 154,615 | -1,323 |
| 107 | Manhattan | Gramercy | 153,456 | 135,506 | -17,950 |
| 236 | Manhattan | Upper East Side North | 150,033 | 148,309 | -1,724 |
| 198 | Queens | Ridgewood | 149,064 | 153,839 | 4,775 |
| 142 | Manhattan | Lincoln Square East | 146,594 | 135,461 | -11,133 |
| 216 | Queens | South Ozone Park | 145,154 | 132,247 | -12,907 |
| 226 | Queens | Sunnyside | 144,649 | 146,237 | 1,588 |
| 87 | Manhattan | Financial District North | 141,037 | 130,609 | -10,428 |
| 41 | Manhattan | Central Harlem | 139,933 | 124,919 | -15,014 |
| 90 | Manhattan | Flatiron | 137,260 | 116,223 | -21,037 |
| 49 | Brooklyn | Clinton Hill | 136,708 | 136,776 | 68 |
| 75 | Manhattan | East Harlem South | 136,288 | 137,584 | 1,296 |
| 141 | Manhattan | Lenox Hill West | 134,537 | 118,202 | -16,335 |
| 25 | Brooklyn | Boerum Hill | 133,696 | 115,774 | -17,922 |
| 92 | Queens | Flushing | 133,007 | 125,905 | -7,102 |
| 186 | Manhattan | Penn Station/Madison Sq West | 132,452 | 147,939 | 15,487 |
| 114 | Manhattan | Greenwich Village South | 131,183 | 111,880 | -19,303 |
| 35 | Brooklyn | Brownsville | 131,045 | 124,671 | -6,374 |
| 14 | Brooklyn | Bay Ridge | 127,798 | 132,038 | 4,240 |
| 239 | Manhattan | Upper West Side South | 127,546 | 117,772 | -9,774 |
| 228 | Brooklyn | Sunset Park West | 125,184 | 130,819 | 5,635 |
| 158 | Manhattan | Meatpacking/West Village West | 125,065 | 109,903 | -15,162 |
| 113 | Manhattan | Greenwich Village North | 123,888 | 103,614 | -20,274 |
| 211 | Manhattan | SoHo | 122,229 | 110,618 | -11,611 |
| 140 | Manhattan | Lenox Hill East | 120,227 | 127,983 | 7,756 |
| 100 | Manhattan | Garment District | 119,446 | 88,023 | -31,423 |
| 247 | Bronx | West Concourse | 119,344 | 108,469 | -10,875 |
| 229 | Manhattan | Sutton Place/Turtle Bay North | 118,297 | 94,546 | -23,751 |
| 243 | Manhattan | Washington Heights North | 118,016 | 106,958 | -11,058 |
| 69 | Bronx | East Concourse/Concourse Village | 115,222 | 113,800 | -1,422 |
| 65 | Brooklyn | Downtown Brooklyn/MetroTech | 114,682 | 99,308 | -15,374 |
| 254 | Bronx | Williamsbridge/Olinville | 114,550 | 99,128 | -15,422 |
| 26 | Brooklyn | Borough Park | 114,363 | 118,518 | 4,155 |
| 223 | Queens | Steinway | 112,642 | 117,875 | 5,233 |
| 213 | Bronx | Soundview/Castle Hill | 112,462 | 110,133 | -2,329 |
| 50 | Manhattan | Clinton West | 112,028 | 91,812 | -20,216 |
| 263 | Manhattan | Yorkville West | 111,369 | 102,567 | -8,802 |
| 233 | Manhattan | UN/Turtle Bay South | 110,794 | 100,197 | -10,597 |
| 72 | Brooklyn | East Flatbush/Remsen Village | 108,787 | 106,401 | -2,386 |
| 33 | Brooklyn | Brooklyn Heights | 108,720 | 104,313 | -4,407 |
| 137 | Manhattan | Kips Bay | 108,437 | 109,628 | 1,191 |
| 260 | Queens | Woodside | 107,730 | 105,186 | -2,544 |
| 169 | Bronx | Mount Hope | 107,621 | 102,192 | -5,429 |
| 91 | Brooklyn | Flatlands | 107,223 | 98,697 | -8,526 |
| 238 | Manhattan | Upper West Side North | 107,203 | 101,954 | -5,249 |
| 159 | Bronx | Melrose South | 106,924 | 108,693 | 1,769 |
| 166 | Manhattan | Morningside Heights | 106,073 | 110,372 | 4,299 |
| 18 | Bronx | Bedford Park | 105,958 | 99,021 | -6,937 |
| 78 | Bronx | East Tremont | 103,960 | 97,753 | -6,207 |
| 143 | Manhattan | Lincoln Square West | 102,268 | 79,548 | -22,720 |
| 197 | Queens | Richmond Hill | 101,449 | 95,212 | -6,237 |
| 174 | Bronx | Norwood | 99,338 | 95,213 | -4,125 |
| 116 | Manhattan | Hamilton Heights | 97,919 | 93,269 | -4,650 |
| 235 | Bronx | University Heights/Morris Heights | 97,481 | 94,441 | -3,040 |
| 205 | Queens | Saint Albans | 95,928 | 83,815 | -12,113 |
| 177 | Brooklyn | Ocean Hill | 95,042 | 93,368 | -1,674 |
| 13 | Manhattan | Battery Park City | 93,218 | 79,407 | -13,811 |
| 51 | Bronx | Co-Op City | 91,613 | 82,775 | -8,838 |
| 71 | Brooklyn | East Flatbush/Farragut | 91,511 | 91,571 | 60 |
| 232 | Manhattan | Two Bridges/Seward Park | 90,462 | 77,765 | -12,697 |
| 242 | Bronx | Van Nest/Morris Park | 88,464 | 90,033 | 1,569 |
| 127 | Manhattan | Inwood | 88,309 | 86,177 | -2,132 |
| 66 | Brooklyn | DUMBO/Vinegar Hill | 87,073 | 75,599 | -11,474 |
| 220 | Bronx | Spuyten Duyvil/Kingsbridge | 85,749 | 74,844 | -10,905 |
| 241 | Bronx | Van Cortlandt Village | 85,720 | 84,099 | -1,621 |
| 167 | Bronx | Morrisania/Melrose | 83,948 | 80,596 | -3,352 |
| 261 | Manhattan | World Trade Center | 83,798 | 75,022 | -8,776 |
| 22 | Brooklyn | Bensonhurst West | 83,338 | 81,511 | -1,827 |
| 189 | Brooklyn | Prospect Heights | 82,204 | 80,518 | -1,686 |
| 157 | Queens | Maspeth | 81,809 | 79,758 | -2,051 |
| 179 | Queens | Old Astoria | 81,037 | 83,391 | 2,354 |
| 62 | Brooklyn | Crown Heights South | 80,423 | 81,104 | 681 |
| 259 | Bronx | Woodlawn/Wakefield | 79,189 | 61,681 | -17,508 |
| 208 | Bronx | Schuylerville/Edgewater Park | 77,920 | 78,619 | 699 |
| 126 | Bronx | Hunts Point | 76,060 | 83,371 | 7,311 |
| 47 | Bronx | Claremont/Bathgate | 75,765 | 71,996 | -3,769 |
| 210 | Brooklyn | Sheepshead Bay | 75,670 | 75,253 | -417 |
| 10 | Queens | Baisley Park | 75,644 | 65,492 | -10,152 |
| 125 | Manhattan | Hudson Sq | 75,396 | 65,370 | -10,026 |
| 56 | Queens | Corona | 75,175 | 66,511 | -8,664 |
| 119 | Bronx | Highbridge | 74,009 | 71,952 | -2,057 |
| 262 | Manhattan | Yorkville East | 73,786 | 64,735 | -9,051 |
| 258 | Queens | Woodhaven | 72,663 | 67,512 | -5,151 |
| 185 | Bronx | Pelham Parkway | 72,069 | 68,250 | -3,819 |
| 63 | Brooklyn | Cypress Hills | 71,831 | 70,176 | -1,655 |
| 85 | Brooklyn | Erasmus | 71,335 | 71,649 | 314 |
| 191 | Queens | Queens Village | 70,879 | 57,384 | -13,495 |
| 215 | Queens | South Jamaica | 70,290 | 60,625 | -9,665 |
| 20 | Bronx | Belmont | 70,253 | 65,771 | -4,482 |
| 123 | Brooklyn | Homecrest | 68,620 | 70,515 | 1,895 |
| 165 | Brooklyn | Midwood | 68,158 | 66,570 | -1,588 |
| 81 | Bronx | Eastchester | 67,265 | 60,662 | -6,603 |
| 21 | Brooklyn | Bensonhurst East | 64,337 | 62,782 | -1,555 |
| 212 | Bronx | Soundview/Bruckner | 64,265 | 61,900 | -2,365 |
| 55 | Brooklyn | Coney Island | 64,153 | 65,447 | 1,294 |
| 173 | Queens | North Corona | 63,711 | 58,344 | -5,367 |
| 88 | Manhattan | Financial District South | 63,315 | 62,338 | -977 |
| 196 | Queens | Rego Park | 62,020 | 56,949 | -5,071 |
| 155 | Brooklyn | Marine Park/Mill Basin | 61,720 | 64,227 | 2,507 |
| 151 | Manhattan | Manhattan Valley | 61,659 | 54,715 | -6,944 |
| 4 | Manhattan | Alphabet City | 61,570 | 53,721 | -7,849 |
| 77 | Brooklyn | East New York/Pennsylvania Avenue | 61,061 | 61,268 | 207 |
| 40 | Brooklyn | Carroll Gardens | 60,706 | 60,025 | -681 |
| 146 | Queens | Long Island City/Queens Plaza | 60,594 | 61,238 | 644 |
| 227 | Brooklyn | Sunset Park East | 59,863 | 63,704 | 3,841 |
| 182 | Bronx | Parkchester | 59,316 | 51,687 | -7,629 |
| 83 | Queens | Elmhurst/Maspeth | 58,715 | 57,016 | -1,699 |
| 248 | Bronx | West Farms/Bronx River | 58,383 | 52,689 | -5,694 |
| 45 | Manhattan | Chinatown | 57,949 | 48,720 | -9,229 |
| 28 | Queens | Briarwood/Jamaica Hills | 57,905 | 55,852 | -2,053 |
| 250 | Bronx | Westchester Village/Unionport | 57,850 | 61,188 | 3,338 |
| 70 | Queens | East Elmhurst | 57,599 | 51,012 | -6,587 |
| 149 | Brooklyn | Madison | 57,129 | 55,954 | -1,175 |
| 136 | Bronx | Kingsbridge Heights | 56,839 | 54,277 | -2,562 |
| 102 | Queens | Glendale | 56,524 | 55,792 | -732 |
| 106 | Brooklyn | Gowanus | 56,483 | 52,815 | -3,668 |
| 121 | Queens | Hillcrest/Pomonok | 55,115 | 54,489 | -626 |
| 32 | Bronx | Bronxdale | 55,014 | 49,577 | -5,437 |
| 200 | Bronx | Riverdale/North Riverdale/Fieldston | 53,211 | 49,063 | -4,148 |
| 160 | Queens | Middle Village | 53,171 | 54,964 | 1,793 |
| 134 | Queens | Kew Gardens | 53,109 | 52,355 | -754 |
| 60 | Bronx | Crotona Park East | 52,967 | 47,672 | -5,295 |
| 152 | Manhattan | Manhattanville | 52,698 | 52,880 | 182 |
| 3 | Bronx | Allerton/Pelham Gardens | 52,642 | 51,298 | -1,344 |
| 206 | Staten Island | Saint George/New Brighton | 52,558 | 54,505 | 1,947 |
| 29 | Brooklyn | Brighton Beach | 50,238 | 52,505 | 2,267 |
| 86 | Queens | Far Rockaway | 50,234 | 41,768 | -8,466 |
| 16 | Queens | Bayside | 49,510 | 48,804 | -706 |
| 209 | Manhattan | Seaport | 48,983 | 44,062 | -4,921 |
| 195 | Brooklyn | Red Hook | 48,930 | 52,225 | 3,295 |
| 94 | Bronx | Fordham South | 48,898 | 43,280 | -5,618 |
| 171 | Queens | Murray Hill-Queens | 48,561 | 47,510 | -1,051 |
| 218 | Queens | Springfield Gardens North | 47,929 | 39,371 | -8,558 |
| 147 | Bronx | Longwood | 47,826 | 45,826 | -2,000 |
| 139 | Queens | Laurelton | 46,825 | 40,121 | -6,704 |
| 193 | Queens | Queensbridge/Ravenswood | 44,941 | 44,712 | -229 |
| 203 | Queens | Rosedale | 44,352 | 32,171 | -12,181 |
| 67 | Brooklyn | Dyker Heights | 44,310 | 44,689 | 379 |
| 135 | Queens | Kew Gardens Hills | 43,385 | 44,328 | 943 |
| 133 | Brooklyn | Kensington | 43,046 | 43,679 | 633 |
| 224 | Manhattan | Stuy Town/Peter Cooper Village | 42,670 | 36,060 | -6,610 |
| 219 | Queens | Springfield Gardens South | 40,419 | 33,175 | -7,244 |
| 180 | Queens | Ozone Park | 40,294 | 35,993 | -4,301 |
| 23 | Staten Island | Bloomfield/Emerson Hill | 38,416 | 43,267 | 4,851 |
| 52 | Brooklyn | Cobble Hill | 38,015 | 33,620 | -4,395 |
| 131 | Queens | Jamaica Estates | 37,055 | 36,547 | -508 |
| 53 | Queens | College Point | 36,474 | 37,414 | 940 |
| 117 | Queens | Hammels/Arverne | 36,367 | 32,863 | -3,504 |
| 217 | Brooklyn | South Williamsburg | 36,175 | 38,427 | 2,252 |
| 124 | Queens | Howard Beach | 35,727 | 34,670 | -1,057 |
| 108 | Brooklyn | Gravesend | 35,584 | 35,897 | 313 |
| 43 | Manhattan | Central Park | 35,098 | 46,228 | 11,130 |
| 257 | Brooklyn | Windsor Terrace | 34,763 | 40,092 | 5,329 |
| 221 | Staten Island | Stapleton | 34,533 | 27,741 | -6,792 |
| 156 | Staten Island | Mariners Harbor | 33,087 | 28,097 | -4,990 |
| 192 | Queens | Queensboro Hill | 32,497 | 30,984 | -1,513 |
| 252 | Queens | Whitestone | 32,008 | 33,589 | 1,581 |
| 24 | Manhattan | Bloomingdale | 31,328 | 28,362 | -2,966 |
| ... first 200 of 265 rows |  |  |  |  |  |

## Most frequent zone-to-zone routes

*Which origin-destination pairs are the most common?*

- **top_route**: East New York -> East New York
- **top_route_trips**: 88,372

![Most frequent zone-to-zone routes](charts/top_routes.png)

| pu_zone | pu_borough | do_zone | do_borough | trips | fare_median | duration_median_min | distance_median_mi |
|---|---|---|---|---|---|---|---|
| East New York | Brooklyn | East New York | Brooklyn | 88,372 | 8.99 | 7.2 | 1.25 |
| JFK Airport | Queens | Outside of NYC | N/A | 77,093 | 114 | 55.5 | 28 |
| LaGuardia Airport | Queens | Outside of NYC | N/A | 64,187 | 108 | 47.9 | 24 |
| Canarsie | Brooklyn | Canarsie | Brooklyn | 51,668 | 8.52 | 6.08 | 1.11 |
| Borough Park | Brooklyn | Borough Park | Brooklyn | 44,192 | 10.2 | 8.45 | 1.01 |
| Crown Heights North | Brooklyn | Crown Heights North | Brooklyn | 37,447 | 9.23 | 7.5 | 1.01 |
| Bay Ridge | Brooklyn | Bay Ridge | Brooklyn | 37,165 | 8.53 | 5.98 | 0.99 |
| Jackson Heights | Queens | Jackson Heights | Queens | 34,411 | 9.02 | 7.62 | 1.02 |
| South Ozone Park | Queens | South Ozone Park | Queens | 33,545 | 8.42 | 6.03 | 1.06 |
| Forest Hills | Queens | Forest Hills | Queens | 33,041 | 9.43 | 7.27 | 1.03 |
| Astoria | Queens | Astoria | Queens | 29,879 | 8.5 | 6.47 | 0.91 |
| Times Sq/Theatre District | Manhattan | Outside of NYC | N/A | 29,556 | 70.6 | 37.3 | 13.2 |
| Park Slope | Brooklyn | Park Slope | Brooklyn | 25,902 | 9.71 | 6.67 | 0.933 |
| Bushwick South | Brooklyn | Bushwick South | Brooklyn | 25,528 | 10.2 | 8.01 | 1.15 |
| Midtown Center | Manhattan | Outside of NYC | N/A | 25,164 | 92.4 | 45 | 17.4 |

## Driver earnings by pickup zone

*Where do drivers earn the most and the least per hour on trip?*

- **pay_per_trip_hour**: 65.1
- **driver_share_of_fare**: 0.772
- **zones_ranked**: 243
- **best_zone**: Randalls Island (Manhattan)
- **best_zone_pay_per_hour**: 97.8
- **worst_zone**: Borough Park (Brooklyn)
- **worst_zone_pay_per_hour**: 56.7

> Zones with at least 5,000 pickups. Pay per hour counts time with a rider on board only, so it overstates hourly income.

![Driver earnings by pickup zone](charts/zone_earnings.png)

| pu_zone_id | trips | pay_per_trip_hour | pay_per_mile | driver_share_of_fare | tip_rate | borough | zone | rank |
|---|---|---|---|---|---|---|---|---|
| 194 | 5,155 | 97.8 | 6.17 | 1.14 | 0.055 | Manhattan | Randalls Island | best |
| 44 | 11,283 | 80 | 3.19 | 0.784 | 0.0499 | Staten Island | Charleston/Tottenville | best |
| 204 | 6,918 | 78.6 | 3.26 | 0.766 | 0.0517 | Staten Island | Rossville/Woodrow | best |
| 132 | 382,669 | 77.8 | 3.41 | 0.753 | 0.0594 | Queens | JFK Airport | best |
| 5 | 6,878 | 75.4 | 3.38 | 0.795 | 0.0571 | Staten Island | Arden Heights | best |
| 84 | 11,734 | 74.2 | 3.5 | 0.783 | 0.0533 | Staten Island | Eltingville/Annadale/Prince's Bay | best |
| 138 | 467,740 | 73.1 | 4.02 | 0.689 | 0.0821 | Queens | LaGuardia Airport | best |
| 64 | 16,607 | 72.9 | 3.45 | 0.802 | 0.0512 | Queens | Douglaston | best |
| 101 | 23,075 | 72.8 | 3.43 | 0.829 | 0.0397 | Queens | Glen Oaks | best |
| 201 | 13,907 | 72.6 | 3.7 | 0.816 | 0.0496 | Queens | Rockaway Park | best |
| 177 | 95,042 | 58.2 | 4.94 | 0.859 | 0.021 | Brooklyn | Ocean Hill | worst |
| 35 | 131,045 | 58.2 | 4.93 | 0.865 | 0.0104 | Brooklyn | Brownsville | worst |
| 85 | 71,335 | 58.1 | 4.94 | 0.855 | 0.0251 | Brooklyn | Erasmus | worst |
| 61 | 285,742 | 58.1 | 5.13 | 0.833 | 0.0364 | Brooklyn | Crown Heights North | worst |
| 225 | 177,042 | 57.9 | 5.22 | 0.829 | 0.0375 | Brooklyn | Stuyvesant Heights | worst |
| 71 | 91,511 | 57.9 | 5.02 | 0.844 | 0.0191 | Brooklyn | East Flatbush/Farragut | worst |
| 188 | 166,879 | 57.8 | 5.11 | 0.843 | 0.0351 | Brooklyn | Prospect-Lefferts Gardens | worst |
| 72 | 108,787 | 57.7 | 5.04 | 0.843 | 0.0136 | Brooklyn | East Flatbush/Remsen Village | worst |
| 217 | 36,175 | 57.4 | 5.49 | 0.801 | 0.0202 | Brooklyn | South Williamsburg | worst |
| 26 | 114,363 | 56.7 | 5.29 | 0.827 | 0.0217 | Brooklyn | Borough Park | worst |

## Company comparison

*How do the ride-hailing companies compare on price, wait and driver pay?*

- **companies**: 2
- **leader**: Uber
- **leader_share**: 0.716

![Company comparison](charts/provider_comparison.png)

| provider | trips | pay_per_trip_hour | pay_per_mile | driver_share_of_fare | tip_rate | fare_mean | fare_per_mile | wait_median_min | market_share |
|---|---|---|---|---|---|---|---|---|---|
| Uber | 16,263,885 | 65.8 | 4.56 | 0.769 | 0.0438 | 29.4 | 5.94 | 4.5 | 0.716 |
| Lyft | 6,435,275 | 63.3 | 4.32 | 0.779 | 0.0556 | 27 | 5.54 | 4.9 | 0.284 |

## Monthly seasonality

*How do demand and fares change across the year?*

- **months**: 12
- **peak_month**: 2026-10
- **peak_demand_index**: 1.05
- **low_month**: 2026-08
- **low_demand_index**: 0.948
- **fare_mean_low_month**: 2026-01
- **fare_mean_low**: 25.7
- **fare_mean_high_month**: 2026-10
- **fare_mean_high**: 28.8

![Monthly seasonality](charts/monthly_trend.png)

| month | trips | days | fare_mean | distance_mean_mi | trips_per_day | demand_index |
|---|---|---|---|---|---|---|
| 2025-11 | 20,796,147 | 30 | 27 | 4.99 | 693,205 | 0.994 |
| 2025-12 | 22,067,383 | 31 | 27.7 | 4.84 | 711,851 | 1.02 |
| 2026-01 | 20,834,065 | 31 | 25.7 | 4.63 | 672,067 | 0.964 |
| 2026-02 | 19,866,010 | 28 | 26.6 | 4.64 | 709,500 | 1.02 |
| 2026-03 | 22,044,316 | 31 | 27.6 | 4.79 | 711,107 | 1.02 |
| 2026-04 | 20,965,804 | 30 | 27.2 | 4.86 | 698,860 | 1 |
| 2026-05 | 22,106,774 | 31 | 28.6 | 4.95 | 713,122 | 1.02 |
| 2026-06 | 20,758,159 | 30 | 28.7 | 4.98 | 691,939 | 0.992 |
| 2026-07 | 20,895,564 | 31 | 27.3 | 4.93 | 674,050 | 0.967 |
| 2026-08 | 20,484,483 | 31 | 26.9 | 4.98 | 660,790 | 0.948 |
| 2026-09 | 20,964,650 | 30 | 28.5 | 5 | 698,822 | 1 |
| 2026-10 | 22,699,160 | 31 | 28.8 | 4.94 | 732,231 | 1.05 |

## Not answerable from this source

- **Passengers per trip** - Uber + Lyft (NYC) does not record: passengers.
- **Cancellations** - TLC trip files contain completed trips only; cancelled requests never appear. Instead: rider wait time by hour (wait_time) shows when the dispatch system is strained.
- **Best and worst drivers** - Records are de-identified: there is no driver or vehicle identifier. Instead: earnings by pickup zone (zone_earnings) and by company (provider_comparison).
- **Best and worst riders** - Records are de-identified: there is no rider identifier. Instead: tip rate and fare distribution (fare_summary, fare_distribution).

