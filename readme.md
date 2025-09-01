# Customer Behavior & Sales Analytics Dashboard

**Project Type:** Business Analytics / Customer Insights  
**Tools:** Python (Pandas, Matplotlib, Seaborn), SQL, Power BI, SQLite, Excel  

---

## 🎯 Project Goal
Analyze sales and customer behavior data to uncover insights, track KPIs, and support business decision-making.  
- Identify top customers and products  
- Understand revenue trends and retention  
- Predict churn and provide actionable recommendations  

---

## 🗂 Dataset
**Olist Brazilian E-Commerce Dataset (Kaggle)**  
Includes the following CSVs:  
- `olist_customers_dataset.csv`  
- `olist_orders_dataset.csv`  
- `olist_order_items_dataset.csv`  
- `olist_order_payments_dataset.csv`  
- `olist_order_reviews_dataset.csv`  
- `olist_products_dataset.csv`  
- `olist_sellers_dataset.csv`  
- `product_category_name_translation.csv`  

**Note:** The dataset is ~100k+ rows. Only samples are included in this repository; full data can be downloaded from [Kaggle](https://www.kaggle.com/olistbr/brazilian-ecommerce).  

---

## ⚙ Project Workflow
1. **Data Preprocessing & SQL Tables**
   - Created **dimension** and **fact** tables (`dim_customers`, `dim_products`, `dim_sellers`, `dim_calendar`, `fact_orders`, `fact_order_items`, `fact_reviews`) in SQLite using `main.py`.
   - Cleaned and joined CSVs using SQL and Python.

2. **Export CSVs for Power BI**
   - Generated CSVs from SQLite for Power BI dashboard using `sql_to_csv.py`.

3. **KPI Calculations**
   - Total Revenue, Orders, AOV, Active Customers, Churn % calculated with Python (`kpi.py`) and DAX in Power BI.

4. **EDA & Visualizations**
   - Heatmaps, Swarm Plots, Line Charts, and Histograms using Python (`charts.py`) to explore patterns in sales and customer behavior.

5. **Power BI Dashboard**
   - Imported CSVs into Power BI  
   - Defined **star schema relationships**:
     - `fact_orders.customer_id → dim_customers.customer_id`  
     - `fact_order_items.order_id → fact_orders.order_id`  
     - `fact_order_items.product_id → dim_products.product_id`  
     - `fact_order_items.seller_id → dim_sellers.seller_id`  
     - `fact_orders.order_purchase_timestamp → dim_calendar.date`  
   - Built visuals for KPIs, time trends, top products/customers, churn, and reviews.  
   - Added slicers for Month/Year, Product Category, and Customer State.

---

## 📊 Power BI Dashboard Preview

![Dashboard Screenshot](./images/Customer_analytics.png)  
---

## 📈 Key Insights
- Total Revenue: `$XX,XXX`  
- Average Order Value (AOV): `$XXX`  
- Top Product Categories: Electronics, Home Appliances, Fashion  
- Top Customers: Highlighted by total spend  
- Customer Churn: `XX%` of customers inactive in last 6 months  
- Revenue Trends: MoM growth visible with seasonal peaks  

---

## 🛠 Tools & Technologies
- **Python:** Pandas, Matplotlib, Seaborn, NumPy  
- **SQL:** SQLite for ETL and table creation  
- **Power BI:** Dashboard, DAX measures, relationships, visuals  
- **Excel / CSV:** Intermediate data handling  

<pre>
project_root/
├── .vscode/
├── csv/                  # CSVs for Power BI
├── data/                 # Original raw datasets
├── images/               # Power BI dashboard Image
├── charts.py             # Python EDA visualizations
├── kpi.py                # KPI calculations
├── main.py               # Table creation & preprocessing
├── ML_churn.py           # ML Model to predict Churn rate
├── olist.db              # SQLite database
├── customer_analytics.pbix  # Power BI report
├── sql_to_csv.py         # Convert SQL tables to CSV
├── project_notebook.ipynb # Optional notebook walkthrough
└── readme.md             # Documentation
</pre>

## 📌 Notes / Assumptions
- Churn defined as customers with **no orders in the last 6 months**.  
- MoM revenue calculated using `dim_calendar` as the date dimension.  
- Python visualizations used for exploratory analysis; Power BI used for dashboard reporting.  

---

## 📂 Next Steps / Enhancements
- Add **predictive insights** for customer retention (e.g., churn probability using XGBoost or logistic regression)  
- Add **geospatial analysis** using customer or seller location  
- Integrate **payment types / installments** into dashboard for deeper financial analysis  

---

## 🔗 Dataset Source
[Olist Brazilian E-Commerce Dataset (Kaggle)](https://www.kaggle.com/olistbr/brazilian-ecommerce)
