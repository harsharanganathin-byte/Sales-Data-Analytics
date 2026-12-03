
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

# Fetch 10 sales records
query = "SELECT * FROM sales LIMIT 10"

df = pd.read_sql(query, connection)

print("\nSales Data:")
print(df)

connection.close()
print("\nConnection closed!")
