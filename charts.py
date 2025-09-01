import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Connect to DB
conn = sqlite3.connect("olist.db")

# ------------------------
# 1. Load necessary tables
# ------------------------
df_orders = pd.read_sql("SELECT * FROM fact_orders", conn)
df_items = pd.read_sql("SELECT * FROM fact_order_items", conn)
df_products = pd.read_sql("SELECT * FROM dim_products", conn)
df_customers = pd.read_sql("SELECT * FROM dim_customers", conn)
df_reviews = pd.read_sql("SELECT * FROM fact_reviews", conn)

conn.close()

# Merge items with products + customers + orders
df = (df_items
      .merge(df_products, on="product_id", how="left")
      .merge(df_orders, on="order_id", how="left")
      .merge(df_customers, on="customer_id", how="left"))

# Add revenue column
df["revenue"] = df["unit_price"] + df["freight_value"]

# Convert order_purchase_timestamp to datetime
df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])

# ------------------------
# 2. Correlation Heatmap
# ------------------------
numeric_cols = ["unit_price", "freight_value", "revenue",
                "product_weight_g", "product_length_cm",
                "product_height_cm", "product_width_cm"]

plt.figure(figsize=(10,6))
sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap (Numeric Features)")
plt.show()

# ------------------------
# 3. Category vs Revenue
# ------------------------
cat_rev = df.groupby("category")["revenue"].sum().sort_values(ascending=False).head(15)

plt.figure(figsize=(10,6))
sns.barplot(x=cat_rev.values, y=cat_rev.index, palette="viridis")
plt.title("Top 15 Product Categories by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Category")
plt.show()

# ------------------------
# 4. City vs Sales
# ------------------------
city_sales = df.groupby("customer_city")["revenue"].sum().sort_values(ascending=False).head(15)

plt.figure(figsize=(10,6))
sns.barplot(x=city_sales.values, y=city_sales.index, palette="mako")
plt.title("Top 15 Cities by Revenue")
plt.xlabel("Revenue")
plt.ylabel("City")
plt.show()

# ------------------------
# 5. Swarm Plot → Revenue by Category
# ------------------------
plt.figure(figsize=(12,6))
sns.swarmplot(data=df.sample(1000), x="category", y="revenue", size=4)
plt.xticks(rotation=90)
plt.title("Revenue Distribution by Product Category (Sampled 1000)")
plt.show()

# ------------------------
# 6. Line Chart → MoM Revenue
# ------------------------
df["order_month"] = df["order_purchase_timestamp"].dt.to_period("M")
monthly_rev = df.groupby("order_month")["revenue"].sum()

plt.figure(figsize=(12,6))
monthly_rev.plot(kind="line", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.show()

# ------------------------
# 7. Histogram → Order Value Distribution
# ------------------------
order_val = df.groupby("order_id")["revenue"].sum()

plt.figure(figsize=(10,6))
plt.hist(order_val, bins=50, color="skyblue", edgecolor="black")
plt.title("Distribution of Order Values")
plt.xlabel("Order Value")
plt.ylabel("Frequency")
plt.show()

# ------------------------
# 8. Review Score Distribution
# ------------------------
plt.figure(figsize=(8,5))
sns.countplot(x="review_score", data=df_reviews, palette="Set2")
plt.title("Distribution of Review Scores")
plt.xlabel("Review Score")
plt.ylabel("Count")
plt.show()
