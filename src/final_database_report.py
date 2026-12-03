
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
    # Step 2: Fetch category analysis
    query = """
    SELECT
        category,
        SUM(sales) AS total_sales,
        SUM(profit) AS total_profit,
        SUM(quantity) AS total_quantity,
        (SUM(profit) / SUM(sales)) * 100 AS profit_margin
    FROM sales
    GROUP BY category
    ORDER BY total_sales DESC
    """

    df = pd.read_sql(query, connection)

    print("\nFinal Database Report:")
    print(df)

    # Step 3: Create folders
    project_folder = Path(__file__).resolve().parent.parent

    reports_folder = project_folder / "reports"
    reports_folder.mkdir(parents=True, exist_ok=True)

    visualization_folder = project_folder / "visualizations"
    visualization_folder.mkdir(parents=True, exist_ok=True)

    # Step 4: Export CSV
    report_path = reports_folder / "final_database_report.csv"
    df.to_csv(report_path, index=False)

    print("\nCSV report saved successfully!")

    # Step 5: Create two charts
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    axes[0].bar(df["category"], df["total_sales"])
    axes[0].set_title("Sales by Category")
    axes[0].set_ylabel("Total Sales")
    axes[0].tick_params(axis="x", rotation=15)

    axes[1].bar(df["category"], df["total_profit"])
    axes[1].set_title("Profit by Category")
    axes[1].set_ylabel("Total Profit")
    axes[1].tick_params(axis="x", rotation=15)

    plt.suptitle("Final Sales Performance Dashboard")
    plt.tight_layout()

    # Step 6: Save chart
    chart_path = visualization_folder / "final_database_dashboard.png"

    plt.savefig(chart_path, dpi=300)

    print("\nFinal dashboard saved successfully!")
    print("Chart location:", chart_path)

    # Step 7: Display chart
    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
