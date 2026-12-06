# Commercial Sales Intelligence & Demand Forecasting

A compact portfolio project demonstrating how product-level sales data can support commercial performance analysis, short-horizon demand forecasting, and inventory-risk triage. The included retail dataset is deterministic synthetic data created for demonstration. It is not company data, does not represent AB InBev, and does not establish real-world business impact.

## Business problem and objectives

Commercial teams need a clear view of which products sell, how demand changes over time, and where available stock may provide limited days of cover. This project demonstrates a reproducible workflow to:

- Summarize sales volume and revenue by product and date using SQLite.
- Explore product-level daily unit sales.
- Establish a transparent weekly seasonal-naive demand forecast and evaluate it using time-ordered validation.
- Flag illustrative low-cover inventory cases for review.
- Present the analysis in an interactive Streamlit dashboard.

These are example analytical capabilities, not measured business outcomes or production recommendations.

## Dataset

`data/sales.csv` contains 730 days of synthetic observations for four fictional products: date, SKU, units sold, unit price, and on-hand stock. The data generator is deterministic (`seed=17`) and adds weekly and annual patterns, gradual trend, and random variation. The dataset is synthetic and has no connection to AB InBev or any real retailer.

## Methodology

The analysis aggregates to daily units sold per SKU. The forecast baseline predicts each date using that SKU's observed units on the same weekday one week earlier (lag 7). It is a seasonal-naive benchmark, not a trained or tuned machine-learning model.

Validation uses three expanding historical cutoffs, each with a 14-day forecast horizon. Training observations precede each validation window. Overall metrics are calculated over all SKU-date predictions: MAE (units), RMSE (units), and WAPE (absolute error divided by total actual units). Per-SKU output currently includes MAE and actual evaluated volume. Metrics describe only this generated sample; they should not be interpreted as expected real-world forecast accuracy.

The inventory screen calculates the latest recorded on-hand quantity divided by average daily sales over the most recent 28 days. It labels cover below seven days as “Review.” It does not model replenishment, lead time, safety stock, service levels, or stockout-censored demand.

## Architecture

```text
src/data.py          Generate/load data and check required columns
src/sql_analysis.py  Load data into in-memory SQLite and run example queries
src/analysis.py      Daily aggregation, temporal backtest, inventory screen
src/pipeline.py      Generate data and save forecast/summary artifacts
app.py               Streamlit dashboard and product filter
```

The pipeline saves `data/sales.csv`, `outputs/forecast.csv`, `outputs/sku_metrics.csv`, `outputs/metrics.json`, and `outputs/eda_summary.json`. The SQL script prints daily sales, product sales/revenue, and average units by weekday. The dashboard computes its views from the CSV when launched.

## Technology

Python, pandas, NumPy, SQLite, and Streamlit.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m src.pipeline
python -m src.sql_analysis
streamlit run app.py
```

The repository includes generated data and outputs, so the dashboard can also be opened directly after installing dependencies. Run the pipeline to regenerate them. The generator uses the current date for the end of its date range, so regenerated dates shift while the random pattern remains seeded.

## Demonstration results

The checked-in generated sample has 2,920 rows (730 dates × four products), 87,572 total units, and synthetic sales value of $257,425.38. The saved three-fold backtest reports MAE 6.35 units, RMSE 8.25 units, and WAPE 17.48%. These figures are descriptive outputs from this synthetic dataset only; they do not show a real commercial result or performance improvement.

## Limitations and next steps

- Sales are treated as demand; when stockouts occur, observed sales can understate customer demand.
- The generated data has no promotions, observed holidays, actual price changes, assortment changes, channels, or operational supply constraints.
- One simple baseline is evaluated; there is no model comparison, tuning, prediction interval, or production monitoring.
- The inventory flag is a screening example, not a replenishment recommendation.
- Potential next steps with suitable real data include data-quality checks, explicit stock availability, promotion/calendar features, benchmark comparisons by SKU and horizon, and inventory policies informed by lead time and target service levels.

## Resume positioning

**Project title:** Commercial Sales Intelligence & Demand Forecasting

- Built a Python and SQLite workflow to aggregate product-level retail data and summarize sales volume, revenue, and weekday patterns.
- Implemented a lag-7 seasonal-naive baseline with three expanding-window backtests at a 14-day horizon; reported MAE, RMSE, and WAPE on synthetic data.
- Developed a Streamlit dashboard for product sales trends, historical validation forecasts, and an illustrative days-of-cover inventory review.

**GitHub repository name:** `commercial-sales-demand-forecasting`

**GitHub description:** Synthetic retail sales analytics project with SQLite queries, a time-validated seasonal-naive forecast, inventory-risk screening, and an interactive Streamlit dashboard.

**Skills demonstrated:** Python, pandas, NumPy, SQL/SQLite, exploratory data analysis, time-series validation, forecast metrics, Streamlit, and business communication.

## Interview notes

Be explicit that the data is synthetic and results are illustrative. Explain why lag 7 is a useful transparent weekly benchmark, why chronological cutoffs match forecasting use, and how MAE, RMSE, and WAPE answer different questions. Be ready to discuss the gap between observed sales and unconstrained demand, and what additional data would be needed before making inventory recommendations.
