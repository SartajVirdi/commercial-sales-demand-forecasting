import json
from pathlib import Path

from src.analysis import backtest, daily_sales
from src.data import generate_sales


def main():
    raw = generate_sales()
    Path("data").mkdir(exist_ok=True)
    Path("outputs").mkdir(exist_ok=True)
    raw.to_csv("data/sales.csv", index=False)
    series = daily_sales(raw)
    forecast, metrics, per_sku = backtest(series)
    forecast.to_csv("outputs/forecast.csv", index=False)
    per_sku.to_csv("outputs/sku_metrics.csv", index=False)
    with open("outputs/metrics.json", "w") as f:
        json.dump(metrics, f, indent=2)
    with open("outputs/eda_summary.json", "w") as f:
        json.dump({"rows": len(raw), "date_min": str(raw.date.min().date()),
                   "date_max": str(raw.date.max().date()), "units": int(raw.units_sold.sum()),
                   "sales_value": round(float((raw.units_sold * raw.unit_price).sum()), 2)}, f, indent=2)
    print(f"Wrote artifacts. Backtest metrics: {metrics}")


if __name__ == "__main__":
    main()
