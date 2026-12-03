
import pymysql
import pandas as pd
import os

# Create reports folder if it doesn't exist
os.makedirs("reports", exist_ok=True)

# Connect to database
connection = pymysql.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="",
    database="sales_db"
)

print("Database connected successfully!")

# Create cursor
cursor = connection.cursor()

# Category-wise analysis
category_query = """
SELECT
    category,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM sales
GROUP BY category;
"""

cursor.execute(category_query)

category_data = cursor.fetchall()

category_df = pd.DataFrame(
    category_data,
    columns=["Category", "Total Sales", "Total Profit"]
)

category_df.to_csv(
    "reports/category_analysis.csv",
    index=False
)

print("Category report saved!")

# Region-wise analysis
region_query = """
SELECT
    region,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM sales
GROUP BY region;
"""

cursor.execute(region_query)

region_data = cursor.fetchall()

region_df = pd.DataFrame(
    region_data,
    columns=["Region", "Total Sales", "Total Profit"]
)

region_df.to_csv(
    "reports/region_analysis.csv",
    index=False
)

print("Region report saved!")

# Close connection
cursor.close()
connection.close()

print("\nAll reports exported successfully!")
