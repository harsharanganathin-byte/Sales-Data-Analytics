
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
    # Step 2: Fetch shipping mode sales
    query = """
    SELECT
        ship_mode,
        SUM(sales) AS total_sales
    FROM sales
    GROUP BY ship_mode
    ORDER BY total_sales DESC
    """

    df = pd.read_sql(query, connection)

    print("\nShipping Mode Sales Analysis:")
    print(df)

    # Step 3: Create bar chart
    plt.figure(figsize=(9, 5))

    plt.bar(df["ship_mode"], df["total_sales"])

    plt.title("Sales by Shipping Mode")
    plt.xlabel("Shipping Mode")
    plt.ylabel("Total Sales")
    plt.tight_layout()

    # Step 4: Save chart
    project_folder = Path(__file__).resolve().parent.parent
    visualization_folder = project_folder / "visualizations"
    visualization_folder.mkdir(parents=True, exist_ok=True)

    chart_path = visualization_folder / "shipping_mode_analysis.png"
    plt.savefig(chart_path)

    print("\nChart saved successfully!")
    print("Saved location:", chart_path)

    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
