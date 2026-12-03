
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
    # Step 2: Fetch category performance
    query = """
    SELECT
        category,
        SUM(sales) AS total_sales,
        SUM(profit) AS total_profit
    FROM sales
    GROUP BY category
    """

    df = pd.read_sql(query, connection)

    print("\nDashboard Data:")
    print(df)

    # Step 3: Create dashboard layout
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    # Chart 1: Category-wise sales
    axes[0].bar(df["category"], df["total_sales"])
    axes[0].set_title("Sales by Category")
    axes[0].set_xlabel("Category")
    axes[0].set_ylabel("Total Sales")

    # Chart 2: Category-wise profit
    axes[1].bar(df["category"], df["total_profit"])
    axes[1].set_title("Profit by Category")
    axes[1].set_xlabel("Category")
    axes[1].set_ylabel("Total Profit")

    plt.suptitle("Sales Performance Dashboard")
    plt.tight_layout()

    # Step 4: Save dashboard
    project_folder = Path(__file__).resolve().parent.parent
    visualization_folder = project_folder / "visualizations"
    visualization_folder.mkdir(parents=True, exist_ok=True)

    chart_path = visualization_folder / "sales_performance_dashboard.png"
    plt.savefig(chart_path, dpi=300)

    print("\nDashboard saved successfully!")
    print("Saved location:", chart_path)

    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
