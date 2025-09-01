import sqlite3
import pandas as pd

# connect to DB
conn = sqlite3.connect("olist.db")

# Build customer features
customer_features = pd.read_sql_query("""
WITH order_revenue AS (
    SELECT 
        o.customer_id,
        o.order_id,
        DATE(o.order_purchase_timestamp) AS order_date,
        SUM(oi.unit_price + oi.freight_value) AS revenue
    FROM fact_orders o
    JOIN fact_order_items oi ON o.order_id = oi.order_id
    GROUP BY o.customer_id, o.order_id
),

customer_summary AS (
    SELECT
        customer_id,
        MAX(order_date) AS last_order_date,
        COUNT(order_id) AS total_orders,
        SUM(revenue) AS total_revenue
    FROM order_revenue
    GROUP BY customer_id
),

review_summary AS (
    SELECT
        o.customer_id,
        AVG(r.review_score) AS avg_review_score
    FROM fact_orders o
    JOIN fact_reviews r ON o.order_id = r.order_id
    GROUP BY o.customer_id
),

churn_label AS (
    SELECT
        customer_id,
        CASE 
            -- churn if no orders in last 6 months (2018-07-01 cutoff example)
            WHEN MAX(order_date) < DATE('2018-07-01') THEN 1 
            ELSE 0 
        END AS churn_flag
    FROM order_revenue
    GROUP BY customer_id
)

SELECT
    c.customer_id,
    -- Recency: Days since last order (using max date in dataset)
    JULIANDAY('2018-12-31') - JULIANDAY(c.last_order_date) AS recency_days,
    c.total_orders AS frequency,
    c.total_revenue AS monetary,
    COALESCE(r.avg_review_score, 0) AS avg_review_score,
    ch.churn_flag
FROM customer_summary c
LEFT JOIN review_summary r ON c.customer_id = r.customer_id
LEFT JOIN churn_label ch ON c.customer_id = ch.customer_id;
""", conn)

conn.close()

# Show sample of engineered features
print("✅ Customer-level feature table (sample):")
print(customer_features.head(10))
