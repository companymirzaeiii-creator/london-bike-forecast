# Can a model beat last week's bicycle rental count?

On 8,385 eligible hours in 2016, gradient boosting reduced mean absolute error by **15.5%** relative to the same hour a week earlier. It beat that baseline in all 12 months. June had the largest absolute improvement, about 127 rentals per hour.

![Monthly errors for three forecasts](results.png)

| 24-hour forecast | MAE (rentals) | RMSE (rentals) |
|---|---:|---:|
| Same hour yesterday | 349.96 | 662.40 |
| Same hour last week | 260.07 | 481.56 |
| Histogram gradient boosting | 219.66 | 396.60 |

## Evaluation protocol

The London bike sharing file contains 17,414 observations. Reindexing on an hourly grid exposes 130 missing hours. Calendar-aligned shifts preserve the meaning of a week across gaps. All methods use the same complete rows.

Training uses 8,132 rows through December 2015. The model stays fixed throughout 2016. For each target hour, the inputs are hour, weekday, month and rentals 24, 48, 168 and 336 hours earlier. The exercise assumes the latest hourly count is available at forecast time. Observed target-hour weather is excluded.

The evaluation covers 8,385 of 8,784 hours in 2016. Missing observations or unavailable lags may bias coverage. Results measure citywide demand. Station-level rebalancing would require station inventories and trip destinations.

## Reproduce

[Source dataset on Kaggle](https://www.kaggle.com/datasets/hmavrodiev/london-bike-sharing-dataset). The first run downloads the public archive and checks its SHA-256 digest against the analyzed snapshot. Raw data stays local. Run from the repository root in a fresh Python 3.13 environment.

    python -m pip install -r requirements.txt
    python analysis.py

The script checks its assumptions and regenerates [the results table](results.csv) and chart. The archive digest is in [dataset.py](dataset.py).
