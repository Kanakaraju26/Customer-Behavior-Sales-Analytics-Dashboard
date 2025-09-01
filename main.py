# import sqlite3
# import pandas as pd

# # create db
# conn = sqlite3.connect("olist.db")

# # load csvs into tables
# files = {
#     "olist_customers": "data/olist_customers_dataset.csv",
#     "olist_orders": "data/olist_orders_dataset.csv",
#     "olist_order_items": "data/olist_order_items_dataset.csv",
#     "olist_order_payments": "data/olist_order_payments_dataset.csv",
#     "olist_order_reviews": "data/olist_order_reviews_dataset.csv",
#     "olist_products": "data/olist_products_dataset.csv",
#     "olist_sellers": "data/olist_sellers_dataset.csv",
#     "olist_geolocation": "data/olist_geolocation_dataset.csv",
#     "olist_category_translation": "data/product_category_name_translation.csv"
# }

# for table, file in files.items():
#     df = pd.read_csv(file)
#     df.to_sql(table, conn, if_exists="replace", index=False)

# conn.close()

import sqlite3

conn = sqlite3.connect("olist.db")
cursor = conn.cursor()

# # 1. Create dim_customers
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS dim_customers AS
# SELECT 
#     customer_id,
#     customer_unique_id,
#     customer_city,
#     customer_state
# FROM olist_customers;
# """)

# # 2. Create dim_products
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS dim_products AS
# SELECT 
#     p.product_id,
#     t.product_category_name_english AS category,
#     p.product_weight_g,
#     p.product_length_cm,
#     p.product_height_cm,
#     p.product_width_cm
# FROM olist_products p
# LEFT JOIN olist_category_translation t
# ON p.product_category_name = t.product_category_name;
# """)

# # 3. Create dim_sellers
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS dim_sellers AS
# SELECT 
#     seller_id,
#     seller_city,
#     seller_state
# FROM olist_sellers;
# """)

# # 4. Create dim_calendar using executescript
# cursor.executescript("""
# CREATE TABLE IF NOT EXISTS dim_calendar AS
# WITH RECURSIVE dates(date) AS (
#     SELECT DATE('2016-01-01')
#     UNION ALL
#     SELECT DATE(date, '+1 day')
#     FROM dates
#     WHERE date < DATE('2018-12-31')
# )
# SELECT 
#     date,
#     STRFTIME('%Y', date) AS year,
#     STRFTIME('%m', date) AS month,
#     STRFTIME('%W', date) AS week,
#     STRFTIME('%w', date) AS dow,
#     CASE WHEN STRFTIME('%w', date) IN ('0','6') THEN 1 ELSE 0 END AS is_weekend
# FROM dates;
# """)

# # 5. Create fact_orders
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS fact_orders AS
# SELECT
#     o.order_id,
#     o.customer_id,
#     o.order_status,
#     o.order_purchase_timestamp,
#     o.order_approved_at,
#     o.order_delivered_carrier_date,
#     o.order_delivered_customer_date,
#     o.order_estimated_delivery_date
# FROM olist_orders o;
# """)

# # 6. Create fact_order_items
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS fact_order_items AS
# SELECT
#     oi.order_id,
#     oi.product_id,
#     oi.seller_id,
#     oi.price AS unit_price,
#     oi.freight_value,
#     oi.order_item_id
# FROM olist_order_items oi;
# """)

# # 7. Create fact_reviews
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS fact_reviews AS
# SELECT
#     review_id,
#     order_id,
#     review_score,
#     review_creation_date
# FROM olist_order_reviews;
# """)

# - Verfying
# cursor.execute("SELECT * FROM dim_customers LIMIT 5;")
# tables = cursor.fetchall()
# print(tables)
# cursor.execute(" SELECT * FROM fact_order_items LIMIT 5;")
# tables = cursor.fetchall()
# print(tables)

cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tb = cursor.fetchall()
print(tb)

# Commit changes and close
conn.commit()
conn.close()


        #  dim_customers      dim_products     dim_sellers
        #         \               |               /
        #          \              |              /
        #           \             |             /
        #            \            |            /
        #             fact_order_items  ←  fact_orders
        #                     |
        #                fact_reviews
        #                     |
        #                dim_calendar
