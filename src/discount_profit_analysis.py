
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
    # Step 2: Fetch discount and profit data
    query = """
    SELECT
        discount,
        AVG(profit) AS average_profit
    FROM sales
    GROUP BY discount
    ORDER BY discount
    """

    df = pd.read_sql(query, connection)

    print("\nDiscount vs Average Profit:")
    print(df)

    # Step 3: Create line chart
    plt.figure(figsize=(9, 5))

    plt.plot(
        df["discount"],
        df["average_profit"],
        marker="o"
    )

    plt.title("Discount vs Average Profit")
    plt.xlabel("Discount")
    plt.ylabel("Average Profit")
    plt.tight_layout()

    # Step 4: Save chart
    project_folder = Path(__file__).resolve().parent.parent
    visualization_folder = project_folder / "visualizations"
    visualization_folder.mkdir(parents=True, exist_ok=True)

    chart_path = visualization_folder / "discount_profit_analysis.png"
    plt.savefig(chart_path)

    print("\nChart saved successfully!")
    print("Saved location:", chart_path)

    plt.show()

finally:
    connection.close()
    print("Database connection closed.")
