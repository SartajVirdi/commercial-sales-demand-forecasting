import numpy as np
import pandas as pd


def daily_sales(data: pd.DataFrame) -> pd.DataFrame:
    return (data.groupby(["date", "sku"], as_index=False)["units_sold"].sum()
            .sort_values(["sku", "date"]).reset_index(drop=True))


def backtest(series: pd.DataFrame, horizon: int = 14, folds: int = 3):
    predictions = []
    for sku, group in series.groupby("sku"):
        group = group.sort_values("date").reset_index(drop=True)
        for fold in range(folds, 0, -1):
            end = len(group) - fold * horizon
            start = end - horizon
            if start < 7:
                continue
            train, test = group.iloc[:end], group.iloc[end:end + horizon].copy()
            lookup = train.set_index("date")["units_sold"]
            test["prediction"] = [lookup.get(d - pd.Timedelta(days=7), np.nan) for d in test.date]
            test["fold"] = folds - fold + 1
            predictions.append(test.dropna(subset=["prediction"]))
    pred = pd.concat(predictions, ignore_index=True)
    error = pred.prediction - pred.units_sold
    metrics = {"MAE": float(error.abs().mean()), "RMSE": float(np.sqrt(np.mean(error ** 2))),
               "WAPE": float(error.abs().sum() / pred.units_sold.sum())}
    per_sku = pred.assign(abs_error=error.abs()).groupby("sku").agg(
        MAE=("abs_error", "mean"), actual_units=("units_sold", "sum")).reset_index()
    return pred, metrics, per_sku


def inventory_risk(data: pd.DataFrame) -> pd.DataFrame:
    latest = data.sort_values("date").groupby("sku").tail(1).copy()
    demand = data[data.date >= data.date.max() - pd.Timedelta(days=27)].groupby("sku").units_sold.mean()
    latest["avg_daily_demand_28d"] = latest.sku.map(demand)
    latest["days_of_cover"] = latest.on_hand / latest.avg_daily_demand_28d.clip(lower=0.01)
    latest["risk"] = np.where(latest.days_of_cover < 7, "Review", "Adequate")
    return latest[["sku", "on_hand", "avg_daily_demand_28d", "days_of_cover", "risk"]]
