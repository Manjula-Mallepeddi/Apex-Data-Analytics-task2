import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("ecommerce.db")

# Load Orders Data
orders = pd.read_sql("SELECT * FROM orders", conn)

# Summary Statistics
print("\nSummary Statistics:\n")
print(orders.describe())

# Histogram - Order Amount
plt.figure()
plt.hist(orders['total_amount'], bins=20)
plt.title("Order Value Distribution")
plt.xlabel("Order Amount")
plt.ylabel("Frequency")
plt.show()

# Monthly Revenue Line Chart
monthly = pd.read_sql("""
SELECT strftime('%Y-%m', order_date) as month,
SUM(total_amount) as revenue
FROM orders
GROUP BY month
ORDER BY month
""", conn)

plt.figure()
plt.plot(monthly['month'], monthly['revenue'])
plt.xticks(rotation=45)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

conn.close()