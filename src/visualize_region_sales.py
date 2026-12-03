
import pymysql
import pandas as pd
import matplotlib.pyplot as plt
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
    # Step 2: Fetch region-wise sales
    query = """
    SELECT region, SUM(sales) AS total_sales
    FROM sales
    GROUP BY region
    ORDER BY total_sales DESC
    """

    df = pd.read_sql(query, connection)

    print("\nRegion-wise Sales:")
    print(df)

    # Step 3: Create bar chart
    plt.figure(figsize=(8, 5))
    plt.bar(df["region"], df["total_sales"])

    plt.title("Region-wise Sales Analysis")
    plt.xlabel("Region")
    plt.ylabel("Total Sales")
    plt.tight_layout()

    # Step 4: Locate visualizations folder
    project_folder = Path(__file__).resolve().parent.parent
    visualization_folder = project_folder / "visualizations"
    visualization_folder.mkdir(parents=True, exist_ok=True)

    # Step 5: Save chart
    chart_path = visualization_folder / "region_sales_from_db.png"
    plt.savefig(chart_path)

    print("\nRegional sales chart saved successfully!")
    print("Saved location:", chart_path)

    # Step 6: Display chart
    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
