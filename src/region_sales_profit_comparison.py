
import pymysql
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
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
    # Step 2: Fetch region-wise sales and profit
    query = """
    SELECT
        region,
        SUM(sales) AS total_sales,
        SUM(profit) AS total_profit
    FROM sales
    GROUP BY region
    ORDER BY total_sales DESC
    """

    df = pd.read_sql(query, connection)

    print("\nRegion-wise Sales and Profit:")
    print(df)

    # Step 3: Prepare chart positions
    x = np.arange(len(df))
    width = 0.35

    # Step 4: Create comparison chart
    plt.figure(figsize=(10, 6))

    plt.bar(x - width/2, df["total_sales"], width, label="Sales")
    plt.bar(x + width/2, df["total_profit"], width, label="Profit")

    plt.xticks(x, df["region"])
    plt.title("Sales vs Profit by Region")
    plt.xlabel("Region")
    plt.ylabel("Amount")
    plt.legend()
    plt.tight_layout()

    # Step 5: Save chart
    project_folder = Path(__file__).resolve().parent.parent
    visualization_folder = project_folder / "visualizations"
    visualization_folder.mkdir(parents=True, exist_ok=True)

    chart_path = visualization_folder / "region_sales_profit_comparison.png"
    plt.savefig(chart_path)

    print("\nChart saved successfully!")
    print("Saved location:", chart_path)

    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
