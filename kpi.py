import sqlite3
import pandas as pd

# connect to your DB
conn = sqlite3.connect("olist.db")

# 1. Total Revenue
total_revenue = pd.read_sql_query("""
SELECT SUM(unit_price + freight_value) AS total_revenue
FROM fact_order_items;
""", conn)

# 2. Number of Orders
num_orders = pd.read_sql_query("""
SELECT COUNT(DISTINCT order_id) AS num_orders
FROM fact_orders;
""", conn)

# 3. Average Order Value (AOV)
aov = pd.read_sql_query("""
SELECT 
    (SELECT SUM(unit_price + freight_value) FROM fact_order_items) * 1.0 /
    (SELECT COUNT(DISTINCT order_id) FROM fact_orders) AS AOV;
""", conn)

# 4. Active Customers
active_customers = pd.read_sql_query("""
SELECT COUNT(DISTINCT customer_id) AS active_customers
FROM fact_orders;
""", conn)

# 5. New vs Returning Customers
new_vs_returning = pd.read_sql_query("""
WITH first_orders AS (
    SELECT customer_id, MIN(order_purchase_timestamp) AS first_order
    FROM fact_orders
    GROUP BY customer_id
)
SELECT 
    CASE WHEN o.order_purchase_timestamp = f.first_order THEN 'New'
         ELSE 'Returning' END AS customer_type,
    COUNT(DISTINCT o.order_id) AS num_orders
FROM fact_orders o
JOIN first_orders f ON o.customer_id = f.customer_id
GROUP BY customer_type;
""", conn)

# 6. Top Products by Revenue (Top 10)
top_products = pd.read_sql_query("""
SELECT p.category, 
       SUM(oi.unit_price + oi.freight_value) AS revenue
FROM fact_order_items oi
JOIN dim_products p ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC
LIMIT 10;
""", conn)

# 7. Month-over-Month Revenue
mom_revenue = pd.read_sql_query("""
SELECT STRFTIME('%Y-%m', o.order_purchase_timestamp) AS month, 
       SUM(oi.unit_price + oi.freight_value) AS revenue
FROM fact_orders o
JOIN fact_order_items oi ON o.order_id = oi.order_id
GROUP BY month
ORDER BY month;
""", conn)

conn.close()

# Show results
print("✅ Total Revenue:\n", total_revenue)
print("\n✅ Number of Orders:\n", num_orders)
print("\n✅ Average Order Value (AOV):\n", aov)
print("\n✅ Active Customers:\n", active_customers)
print("\n✅ New vs Returning Customers:\n", new_vs_returning)
print("\n✅ Top 10 Products by Revenue:\n", top_products)
print("\n✅ Month-over-Month Revenue:\n", mom_revenue)
