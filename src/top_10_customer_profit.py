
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
    # Step 2: Fetch top 10 profitable customers
    query = """
    SELECT
        customer_name,
        SUM(profit) AS total_profit
    FROM sales
    GROUP BY customer_id, customer_name
    ORDER BY total_profit DESC
    LIMIT 10
    """

    df = pd.read_sql(query, connection)

    print("\nTop 10 Customers by Profit:")
    print(df)

    # Step 3: Create chart
    plt.figure(figsize=(11, 6))

    plt.barh(df["customer_name"], df["total_profit"])

    plt.title("Top 10 Customers by Profit")
    plt.xlabel("Total Profit")
    plt.ylabel("Customer Name")
    plt.gca().invert_yaxis()
    plt.tight_layout()

    # Step 4: Save chart
    project_folder = Path(__file__).resolve().parent.parent
    visualization_folder = project_folder / "visualizations"
    visualization_folder.mkdir(parents=True, exist_ok=True)

    chart_path = visualization_folder / "top_10_customer_profit.png"
    plt.savefig(chart_path)

    print("\nChart saved successfully!")
    print("Saved location:", chart_path)

    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
