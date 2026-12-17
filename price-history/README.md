---
license: cc-by-4.0
language:
- en
- zh
pretty_name: Taiwan GPU Rental Price History (ZaoSeq Compute)
tags:
- gpu
- cloud-computing
- pricing
- time-series
- taiwan
size_categories:
- 1K<n<10K
configs:
- config_name: daily
  data_files: daily.csv
  default: true
- config_name: latest
  data_files: latest.csv
---

# Taiwan GPU Rental Price History

Hourly GPU rental prices on [ZaoSeq Compute](https://compute.zaoseq.com/en/), a pay-as-you-go GPU cloud in Taiwan billed by the second: the lowest, highest and median price per GPU per hour for each GPU model, with Dedicated and Economy configurations kept apart. Prices are in New Taiwan dollars (TWD) and include 5% business tax.

中文：ZaoSeq Compute 各 GPU 型號每卡每小時的最低價、最高價與中位數紀錄，專用型與經濟型分開，新台幣含 5% 營業稅。

- Live page and charts: [compute.zaoseq.com/en/price-history/](https://compute.zaoseq.com/en/price-history/) ([中文](https://compute.zaoseq.com/price-history/))
- Current prices: [compute.zaoseq.com/en/prices/](https://compute.zaoseq.com/en/prices/)
- Source files, rebuilt every 6 hours: [gpu-price-history.csv](https://compute.zaoseq.com/data/gpu-price-history.csv), [gpu-price-history.json](https://compute.zaoseq.com/data/gpu-price-history.json)

The data is for reference. The price shown before a machine is launched is the one that applies.

## Files

| File | Content |
| --- | --- |
| `daily.csv` | Daily rows (Taipei calendar days), accumulated since the first upload. Rows are never removed, so this file keeps history beyond the 90 days shown on the website. |
| `latest.csv` | The website's current file as published: price changes for the last 24 hours, hourly rows for 7 days and daily rows for 90 days. |

## Columns

| Column | Meaning |
| --- | --- |
| `model` | GPU model, for example `RTX 4090 24GB` |
| `mode` | `dedicated` (a whole GPU for one user) or `economy` (a physical GPU shared between users; performance varies with the node and with other users of the card) |
| `granularity` | `change`, `hour` or `day` |
| `start_utc`, `end_utc` | Interval covered by the row, ISO 8601 in UTC |
| `lowest_twd` | Lowest price per GPU per hour in the interval, TWD |
| `highest_twd` | Highest of the per-sample lowest prices in the interval, TWD |
| `median_twd` | Median price per GPU per hour across the listed configurations, as of the last sample in the interval, TWD |

## Method

- Every 5 minutes, the lowest and median hourly price per GPU is recorded for each GPU model and each mode from the public offer list. A point is stored only when a value changes or after a gap of more than 15 minutes.
- Hourly and daily rows aggregate those points; days follow Taipei time (UTC+8).
- Only prices and times are published. The number of configurations, stock, available GPU count and machine sources are not included.

## License and citation

CC BY 4.0. Please credit "ZaoSeq Compute" and link to https://compute.zaoseq.com/en/price-history/.
