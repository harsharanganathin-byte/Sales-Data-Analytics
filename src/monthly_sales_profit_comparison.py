
import pymysql
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Step 1: Connect to database
connection = pymysql.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="",
    database="sales_db"
)

print("Database connected successfully!")

try:
    # Step 2: Fetch monthly sales and profit
    query = """
    SELECT
        DATE_FORMAT(order_date, '%Y-%m') AS month,
        SUM(sales) AS total_sales,
        SUM(profit) AS total_profit
    FROM sales
    GROUP BY month
    ORDER BY month
    """

    df = pd.read_sql(query, connection)

    print("\nMonthly Sales and Profit:")
    print(df)

    # Step 3: Create line chart
    plt.figure(figsize=(14, 6))

    plt.plot(df["month"], df["total_sales"], marker="o", label="Sales")
    plt.plot(df["month"], df["total_profit"], marker="o", label="Profit")

    plt.title("Monthly Sales vs Profit")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.xticks(rotation=90)
    plt.legend()
    plt.tight_layout()

    # Step 4: Save chart
    project_folder = Path(__file__).resolve().parent.parent
    visualization_folder = project_folder / "visualizations"
    visualization_folder.mkdir(parents=True, exist_ok=True)

    chart_path = visualization_folder / "monthly_sales_profit_comparison.png"
    plt.savefig(chart_path)

    print("\nChart saved successfully!")
    print("Saved location:", chart_path)

    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
