import sqlite3
import pandas as pd
import random
from datetime import datetime, timedelta

conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

# Create Tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    city TEXT,
    signup_date TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    category TEXT,
    price REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT,
    total_amount REAL
)
""")

# Insert Sample Customers
cities = ["Hyderabad", "Chennai", "Mumbai", "Delhi"]
for i in range(1, 51):
    cursor.execute("INSERT INTO customers VALUES (?, ?, ?, ?, ?)",
                   (i, f"Customer_{i}", random.randint(18, 60),
                    random.choice(cities),
                    str(datetime.now() - timedelta(days=random.randint(1, 365)))))

# Insert Products
categories = ["Electronics", "Clothing", "Home", "Beauty"]
for i in range(1, 21):
    cursor.execute("INSERT INTO products VALUES (?, ?, ?, ?)",
                   (i, f"Product_{i}", random.choice(categories),
                    random.randint(500, 5000)))

# Insert Orders
for i in range(1, 201):
    cursor.execute("INSERT INTO orders VALUES (?, ?, ?, ?)",
                   (i, random.randint(1, 50),
                    str(datetime.now() - timedelta(days=random.randint(1, 180))),
                    random.randint(1000, 10000)))

conn.commit()
conn.close()

print("Database created successfully!")