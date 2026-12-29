import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from dataset import dataset

with dataset() as archive:
    raw = pd.read_csv(archive.open("london_merged.csv"), parse_dates=["timestamp"])
counts = raw.set_index("timestamp").cnt.sort_index().asfreq("h")
print("Rows, missing hours", len(raw), counts.isna().sum())
frame = pd.DataFrame({"target": counts, "hour": counts.index.hour,
                      "weekday": counts.index.dayofweek, "month": counts.index.month})
for hours in (24, 48, 168, 336):
    frame[f"lag{hours}"] = counts.shift(hours)
frame = frame.dropna()
train = frame.loc[:"2015-12-31"]
test = frame.loc["2016-01-01":"2016-12-31"]
assert train.index.max() < test.index.min()
assert (test.lag168 == counts.reindex(test.index - pd.Timedelta(hours=168)).values).all()
model = HistGradientBoostingRegressor(random_state=7, early_stopping=False)
model.fit(train.drop(columns="target"), train.target)
predictions = test[["lag24", "lag168"]].copy()
predictions["boosting"] = model.predict(test.drop(columns="target")).clip(min=0)
errors = predictions.sub(test.target, axis=0)
print(len(train), len(test), errors.abs().mean(), errors.pow(2).mean().pow(.5))
monthly = errors.abs().resample("MS").mean()
monthly.to_csv("results.csv")
monthly.index = monthly.index.strftime("%b")
chart = monthly.plot(marker="o", figsize=(9, 5), color=["#98a9b5", "#e38144", "#156582"])
chart.set(title="London bike demand | 24-hour horizon", ylabel="Mean absolute error (rentals)",
          xlabel="2016", xticks=range(12), xticklabels=monthly.index)
chart.figure.savefig("results.png", dpi=150, bbox_inches="tight")
