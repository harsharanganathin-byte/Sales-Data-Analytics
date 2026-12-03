
import pymysql
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# Step 1: Connect to MariaDB
connection = pymysql.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="",
    database="sales_db"
)

print("Database connected successfully!")

try:
    # Step 2: Fetch sales and profit by category
    query = """
    SELECT
        category,
        SUM(sales) AS total_sales,
        SUM(profit) AS total_profit
    FROM sales
    GROUP BY category
    """

    df = pd.read_sql(query, connection)

    print("\nSales and Profit Comparison:")
    print(df)

    # Step 3: Set bar positions
    x = np.arange(len(df))
    width = 0.35

    # Step 4: Create grouped bar chart
    plt.figure(figsize=(10, 6))

    plt.bar(
        x - width / 2,
        df["total_sales"],
        width,
        label="Sales"
    )

    plt.bar(
        x + width / 2,
        df["total_profit"],
        width,
        label="Profit"
    )

    plt.title("Sales vs Profit by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.xticks(x, df["category"])
    plt.legend()
    plt.tight_layout()

    # Step 5: Locate visualizations folder
    project_folder = Path(__file__).resolve().parent.parent
    visualization_folder = project_folder / "visualizations"
    visualization_folder.mkdir(parents=True, exist_ok=True)

    # Step 6: Save chart
    chart_path = visualization_folder / "sales_profit_comparison.png"
    plt.savefig(chart_path)

    print("\nComparison chart saved successfully!")
    print("Saved location:", chart_path)

    # Step 7: Display chart
    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
