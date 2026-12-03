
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
    # Step 2: Fetch category-wise sales
    query = """
    SELECT category, SUM(sales) AS total_sales
    FROM sales
    GROUP BY category
    """

    df = pd.read_sql(query, connection)

    print("\nCategory-wise Sales:")
    print(df)

    # Step 3: Create the bar chart
    plt.figure(figsize=(8, 5))
    plt.bar(df["category"], df["total_sales"])

    plt.title("Category-wise Sales Analysis")
    plt.xlabel("Category")
    plt.ylabel("Total Sales")
    plt.tight_layout()

    # Step 4: Find the project visualizations folder
    project_folder = Path(__file__).resolve().parent.parent
    visualization_folder = project_folder / "visualizations"

    # Create folder if it does not exist
    visualization_folder.mkdir(parents=True, exist_ok=True)

    # Step 5: Save the chart
    chart_path = visualization_folder / "category_sales_from_db.png"
    plt.savefig(chart_path)

    print("\nChart saved successfully!")
    print("Saved location:", chart_path)

    # Step 6: Display the chart
    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
