import sqlite3
import pandas as pd

# connect to db
conn = sqlite3.connect("olist.db")

# list of tables
tables = [
    "olist_customers",
    "olist_orders",
    "olist_order_items",
    "olist_order_payments",
    "olist_order_reviews",
    "olist_products",
    "olist_sellers",
    "olist_geolocation",
    "olist_category_translation",
    "dim_customers",
    "dim_products",
    "dim_sellers",
    "dim_calendar",
    "fact_orders",
    "fact_order_items",
    "fact_reviews"
]

# export each table to CSV
for table in tables:
    df = pd.read_sql_query(f"SELECT * FROM {table}", conn)
    df.to_csv(f"csv/{table}.csv", index=False)
    print(f"✅ Exported {table}.csv")

conn.close()
