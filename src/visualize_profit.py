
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
    # Step 2: Fetch category-wise profit
    query = """
    SELECT category, SUM(profit) AS total_profit
    FROM sales
    GROUP BY category
    """

    df = pd.read_sql(query, connection)

    print("\nCategory-wise Profit:")
    print(df)

    # Step 3: Create bar chart
    plt.figure(figsize=(8, 5))
    plt.bar(df["category"], df["total_profit"])

    plt.title("Category-wise Profit Analysis")
    plt.xlabel("Category")
    plt.ylabel("Total Profit")
    plt.tight_layout()

    # Step 4: Find visualizations folder
    project_folder = Path(__file__).resolve().parent.parent
    visualization_folder = project_folder / "visualizations"
    visualization_folder.mkdir(parents=True, exist_ok=True)

    # Step 5: Save chart
    chart_path = visualization_folder / "category_profit_from_db.png"
    plt.savefig(chart_path)

    print("\nProfit chart saved successfully!")
    print("Saved location:", chart_path)

    # Step 6: Display chart
    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
