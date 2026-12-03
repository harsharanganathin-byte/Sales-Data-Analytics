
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
    # Step 2: Fetch subcategory-wise sales
    query = """
    SELECT
        sub_category,
        SUM(sales) AS total_sales
    FROM sales
    GROUP BY sub_category
    ORDER BY total_sales DESC
    """

    df = pd.read_sql(query, connection)

    print("\nSubcategory-wise Sales:")
    print(df)

    # Step 3: Create horizontal bar chart
    plt.figure(figsize=(10, 7))

    plt.barh(df["sub_category"], df["total_sales"])

    plt.title("Subcategory-wise Sales Analysis")
    plt.xlabel("Total Sales")
    plt.ylabel("Subcategory")
    plt.gca().invert_yaxis()
    plt.tight_layout()

    # Step 4: Locate visualizations folder
    project_folder = Path(__file__).resolve().parent.parent
    visualization_folder = project_folder / "visualizations"
    visualization_folder.mkdir(parents=True, exist_ok=True)

    # Step 5: Save chart
    chart_path = visualization_folder / "subcategory_sales_from_db.png"
    plt.savefig(chart_path)

    print("\nSubcategory chart saved successfully!")
    print("Saved location:", chart_path)

    # Step 6: Display chart
    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
