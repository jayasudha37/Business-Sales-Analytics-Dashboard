import sqlite3

connection = sqlite3.connect("superstore.db")
cursor = connection.cursor()

cursor.execute("""
SELECT
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin,
    COUNT(DISTINCT "Order ID") AS Total_Orders,
    COUNT(DISTINCT "Customer ID") AS Total_Customers,
    COUNT(DISTINCT "Product ID") AS Total_Products
FROM superstore
""")

result = cursor.fetchone()

print("Final Business Summary")
print("=" * 60)
print("Total Sales:", result[0])
print("Total Profit:", result[1])
print("Profit Margin:", result[2], "%")
print("Total Orders:", result[3])
print("Total Customers:", result[4])
print("Total Products:", result[5])

connection.close()