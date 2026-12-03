
import pymysql
import pandas as pd

# Connect to database
connection = pymysql.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="",
    database="sales_db"
)

print("Connected successfully!")

# Create cursor
cursor = connection.cursor()

# Query 1: Category-wise sales and profit
query1 = """
SELECT
    category,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM sales
GROUP BY category
ORDER BY total_sales DESC;
"""

cursor.execute(query1)
results1 = cursor.fetchall()

df1 = pd.DataFrame(
    results1,
    columns=["Category", "Total Sales", "Total Profit"]
)

print("\nCATEGORY-WISE PERFORMANCE")
print(df1.to_string(index=False))


# Query 2: Region-wise sales and profit
query2 = """
SELECT
    region,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit
FROM sales
GROUP BY region
ORDER BY total_sales DESC;
"""

cursor.execute(query2)
results2 = cursor.fetchall()

df2 = pd.DataFrame(
    results2,
    columns=["Region", "Total Sales", "Total Profit"]
)

print("\nREGION-WISE PERFORMANCE")
print(df2.to_string(index=False))

# Close connection
cursor.close()
connection.close()

print("\nAnalysis completed successfully!")
