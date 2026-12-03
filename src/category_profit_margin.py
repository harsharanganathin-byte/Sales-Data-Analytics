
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
    # Step 2: Calculate category-wise profit margin
    query = """
    SELECT
        category,
        SUM(sales) AS total_sales,
        SUM(profit) AS total_profit,
        (SUM(profit) / SUM(sales)) * 100 AS profit_margin
    FROM sales
    GROUP BY category
    ORDER BY profit_margin DESC
    """

    df = pd.read_sql(query, connection)

    print("\nCategory-wise Profit Margin:")
    print(df)

    # Step 3: Create bar chart
    plt.figure(figsize=(9, 5))

    plt.bar(df["category"], df["profit_margin"])

    plt.title("Profit Margin by Category")
    plt.xlabel("Category")
    plt.ylabel("Profit Margin (%)")
    plt.tight_layout()

    # Step 4: Save chart
    project_folder = Path(__file__).resolve().parent.parent
    visualization_folder = project_folder / "visualizations"
    visualization_folder.mkdir(parents=True, exist_ok=True)

    chart_path = visualization_folder / "category_profit_margin.png"
    plt.savefig(chart_path)

    print("\nChart saved successfully!")
    print("Saved location:", chart_path)

    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
