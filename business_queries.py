import sqlite3
import pandas as pd

conn = sqlite3.connect("ecommerce.db")

# 1. Top 5 Customers by Spending
query1 = """
SELECT c.name, SUM(o.total_amount) as total_spent
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.name
ORDER BY total_spent DESC
LIMIT 5;
"""

df1 = pd.read_sql(query1, conn)
print("\nTop 5 Customers:\n", df1)

# 2. Monthly Revenue Trend
query2 = """
SELECT strftime('%Y-%m', order_date) as month,
SUM(total_amount) as monthly_revenue
FROM orders
GROUP BY month
ORDER BY month;
"""

df2 = pd.read_sql(query2, conn)
print("\nMonthly Revenue:\n", df2)

# 3. Revenue by City
query3 = """
SELECT c.city, SUM(o.total_amount) as revenue
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.city
ORDER BY revenue DESC;
"""

df3 = pd.read_sql(query3, conn)
print("\nRevenue by City:\n", df3)

conn.close()