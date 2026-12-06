import pandas as pd
import streamlit as st

from src.analysis import backtest, daily_sales, inventory_risk
from src.data import load_or_create


st.set_page_config(page_title="Commercial Sales Intelligence & Demand Forecasting", layout="wide")
st.title("Commercial Sales Intelligence & Demand Forecasting")
st.caption("Sales performance · demand forecast baseline · inventory cover review")
st.caption("Demonstration only · deterministic synthetic retail data · no AB InBev data")

data = load_or_create()
skus = sorted(data.sku.unique())
selected = st.multiselect("Products", skus, default=skus)
filtered = data[data.sku.isin(selected)]
series = daily_sales(filtered)
forecast, metrics, per_sku = backtest(series)

left, middle, right = st.columns(3)
left.metric("Units sold", f"{filtered.units_sold.sum():,}")
middle.metric("Sales value", f"${(filtered.units_sold * filtered.unit_price).sum():,.0f}")
right.metric("Backtest WAPE", f"{metrics['WAPE']:.1%}")

st.subheader("Daily sales")
st.line_chart(series.pivot(index="date", columns="sku", values="units_sold"))
st.subheader("Historical 14-day validation forecasts")
if not forecast.empty:
    chart = forecast.melt(id_vars=["date", "sku"], value_vars=["units_sold", "prediction"],
                          var_name="series", value_name="units")
    chart["label"] = chart["sku"] + " · " + chart["series"].map(
        {"units_sold": "actual", "prediction": "forecast"})
    st.line_chart(chart.pivot(index="date", columns="label", values="units"))
st.write("Backtest metrics", metrics)
st.dataframe(per_sku, use_container_width=True)
st.subheader("Illustrative inventory review")
st.dataframe(inventory_risk(filtered), use_container_width=True)
st.caption("Forecast: prior-week same-day seasonal naive. Validation: three expanding cutoffs, 14 days each.")
