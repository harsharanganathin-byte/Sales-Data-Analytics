
import pymysql

print("Starting PyMySQL connection...")

try:
    connection = pymysql.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="",
        database="sales_db",
        connect_timeout=5
    )

    print("SUCCESS! Connected to Sales Database!")

    cursor = connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM sales")

    result = cursor.fetchone()

    print("Total sales records:", result[0])

    cursor.close()
    connection.close()

    print("Connection closed successfully!")

except Exception as e:
    print("Connection failed!")
    print("Error:", e)
