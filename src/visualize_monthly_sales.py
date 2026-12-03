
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
    # Step 2: Fetch monthly sales
    query = """
    SELECT
        DATE_FORMAT(order_date, '%Y-%m') AS month,
        SUM(sales) AS total_sales
    FROM sales
    GROUP BY DATE_FORMAT(order_date, '%Y-%m')
    ORDER BY month
    """

    df = pd.read_sql(query, connection)

    print("\nMonthly Sales:")
    print(df)

    # Step 3: Create line chart
    plt.figure(figsize=(12, 6))
    plt.plot(df["month"], df["total_sales"], marker="o")

    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()

    # Step 4: Locate visualizations folder
    project_folder = Path(__file__).resolve().parent.parent
    visualization_folder = project_folder / "visualizations"
    visualization_folder.mkdir(parents=True, exist_ok=True)

    # Step 5: Save chart
    chart_path = visualization_folder / "monthly_sales_from_db.png"
    plt.savefig(chart_path)

    print("\nMonthly sales chart saved successfully!")
    print("Saved location:", chart_path)

    # Step 6: Display chart
    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
