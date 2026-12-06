from pathlib import Path

import numpy as np
import pandas as pd


PRODUCTS = {"Pale Ale": 1.00, "Lager": 1.45, "Wheat Beer": 0.72, "Zero Alcohol": 0.55}


def generate_sales(days: int = 730, seed: int = 17) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    dates = pd.date_range(end=pd.Timestamp.today().normalize() - pd.Timedelta(days=1), periods=days)
    rows = []
    for sku, scale in PRODUCTS.items():
        stock = int(200 + scale * 400)
        for i, date in enumerate(dates):
            weekly = 1.25 if date.dayofweek in (4, 5) else (0.82 if date.dayofweek == 0 else 1.0)
            yearly = 1 + 0.12 * np.sin(2 * np.pi * i / 365)
            mean = scale * (22 + 0.025 * i) * weekly * yearly
            units = int(rng.poisson(max(1, mean)))
            price = round(2.2 + scale * 0.7 + rng.normal(0, 0.04), 2)
            rows.append((date, sku, units, price, stock))
            stock = max(0, stock - units + int(mean * 1.03))
    return pd.DataFrame(rows, columns=["date", "sku", "units_sold", "unit_price", "on_hand"])


def load_or_create(path: str = "data/sales.csv") -> pd.DataFrame:
    file = Path(path)
    if not file.exists():
        file.parent.mkdir(parents=True, exist_ok=True)
        generate_sales().to_csv(file, index=False)
    data = pd.read_csv(file, parse_dates=["date"])
    required = {"date", "sku", "units_sold", "unit_price", "on_hand"}
    missing = required - set(data.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    return data
