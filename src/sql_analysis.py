import sqlite3

import pandas as pd

from src.data import load_or_create


QUERIES = {
    "daily_sales": "SELECT date, sku, SUM(units_sold) AS units FROM sales GROUP BY date, sku ORDER BY date, sku",
    "sku_summary": "SELECT sku, SUM(units_sold) AS units, ROUND(SUM(units_sold * unit_price),2) AS revenue FROM sales GROUP BY sku ORDER BY revenue DESC",
    "weekday_mix": "SELECT strftime('%w', date) AS weekday, ROUND(AVG(units_sold),2) AS avg_units FROM sales GROUP BY weekday ORDER BY weekday",
}


def main():
    db = sqlite3.connect(":memory:")
    load_or_create().to_sql("sales", db, index=False, if_exists="replace")
    for name, query in QUERIES.items():
        print(f"\n{name}\n{pd.read_sql_query(query, db).head(10).to_string(index=False)}")


if __name__ == "__main__":
    main()
