
import pymysql
import pandas as pd

# Step 1: Connect to database
connection = pymysql.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="",
    database="sales_db"
)

print("Database connected successfully!")

# Step 2: Fetch all sales records
query = "SELECT * FROM sales"

df = pd.read_sql(query, connection)

# Step 3: Close connection
connection.close()

print("\nData retrieved successfully!")

# Step 4: Calculate KPIs
total_records = len(df)
total_sales = df["sales"].sum()
total_profit = df["profit"].sum()
total_quantity = df["quantity"].sum()
total_orders = df["order_id"].nunique()

# Step 5: Display results
print("\n========== SALES ANALYSIS ==========")

print("Total Records:", total_records)
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Quantity:", total_quantity)
print("Total Orders:", total_orders)

print("====================================")
