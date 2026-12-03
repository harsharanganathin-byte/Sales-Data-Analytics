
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
    # Step 2: Fetch category-wise quantity
    query = """
    SELECT
        category,
        SUM(quantity) AS total_quantity
    FROM sales
    GROUP BY category
    ORDER BY total_quantity DESC
    """

    df = pd.read_sql(query, connection)

    print("\nCategory-wise Quantity Sold:")
    print(df)

    # Step 3: Create bar chart
    plt.figure(figsize=(9, 5))

    plt.bar(df["category"], df["total_quantity"])

    plt.title("Quantity Sold by Category")
    plt.xlabel("Category")
    plt.ylabel("Total Quantity")
    plt.tight_layout()

    # Step 4: Save chart
    project_folder = Path(__file__).resolve().parent.parent
    visualization_folder = project_folder / "visualizations"
    visualization_folder.mkdir(parents=True, exist_ok=True)

    chart_path = visualization_folder / "category_quantity_analysis.png"
    plt.savefig(chart_path)

    print("\nChart saved successfully!")
    print("Saved location:", chart_path)

    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
