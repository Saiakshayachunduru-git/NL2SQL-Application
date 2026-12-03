
import sqlite3
from datetime import date, timedelta
import random

random.seed(42)

conn = sqlite3.connect("business.db")
cursor = conn.cursor()

# Enable foreign key constraints
cursor.execute("PRAGMA foreign_keys = ON")

# 1. Customers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL,
    city TEXT,
    region TEXT,
    email TEXT
)
""")

# 2. Products table
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT,
    price REAL
)
""")

# 3. Orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date DATE,
    status TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

# 4. Order items table
cursor.execute("""
CREATE TABLE IF NOT EXISTS order_items (
    item_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
""")

# 5. Payments table
cursor.execute("""
CREATE TABLE IF NOT EXISTS payments (
    payment_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    amount REAL,
    payment_method TEXT,
    payment_status TEXT,
    FOREIGN KEY (order_id) REFERENCES orders(order_id)
)
""")

# Insert customers
customers = [
    ("Rahul Sharma", "Hyderabad", "South", "rahul@email.com"),
    ("Priya Reddy", "Bangalore", "South", "priya@email.com"),
    ("Amit Kumar", "Mumbai", "West", "amit@email.com"),
    ("Sneha Patel", "Pune", "West", "sneha@email.com"),
    ("Arjun Mehta", "Delhi", "North", "arjun@email.com"),
    ("Neha Singh", "Chennai", "South", "neha@email.com"),
    ("Kiran Rao", "Kolkata", "East", "kiran@email.com"),
    ("Ananya Das", "Hyderabad", "South", "ananya@email.com"),
    ("Vikram Joshi", "Jaipur", "North", "vikram@email.com"),
    ("Meera Nair", "Kochi", "South", "meera@email.com")
]

cursor.executemany("""
INSERT OR IGNORE INTO customers
(customer_name, city, region, email)
VALUES (?, ?, ?, ?)
""", customers)

# Insert products
products = [
    ("Laptop", "Electronics", 55000),
    ("Smartphone", "Electronics", 25000),
    ("Headphones", "Accessories", 2000),
    ("Keyboard", "Accessories", 1500),
    ("Monitor", "Electronics", 12000),
    ("Office Chair", "Furniture", 8000),
    ("Desk", "Furniture", 10000),
    ("Mouse", "Accessories", 800)
]

cursor.executemany("""
INSERT OR IGNORE INTO products
(product_name, category, price)
VALUES (?, ?, ?)
""", products)

# Generate sample orders, items and payments
statuses = ["Delivered", "Shipped", "Pending", "Cancelled"]
methods = ["UPI", "Credit Card", "Debit Card", "Net Banking"]

existing = cursor.execute(
    "SELECT COUNT(*) FROM orders"
).fetchone()[0]

if existing == 0:
    for order_id in range(1, 101):
        customer_id = random.randint(1, 10)
        order_date = date.today() - timedelta(
            days=random.randint(0, 180)
        )
        status = random.choice(statuses)

        cursor.execute("""
        INSERT INTO orders
        (order_id, customer_id, order_date, status)
        VALUES (?, ?, ?, ?)
        """, (order_id, customer_id, order_date, status))

        total = 0

        for _ in range(random.randint(1, 3)):
            product_id = random.randint(1, 8)
            quantity = random.randint(1, 4)

            price = cursor.execute("""
            SELECT price FROM products
            WHERE product_id = ?
            """, (product_id,)).fetchone()[0]

            total += price * quantity

            cursor.execute("""
            INSERT INTO order_items
            (order_id, product_id, quantity)
            VALUES (?, ?, ?)
            """, (order_id, product_id, quantity))

        payment_status = (
            "Paid" if status == "Delivered"
            else random.choice(["Paid", "Unpaid"])
        )

        cursor.execute("""
        INSERT INTO payments
        (order_id, amount, payment_method, payment_status)
        VALUES (?, ?, ?, ?)
        """, (
            order_id,
            total,
            random.choice(methods),
            payment_status
        ))

conn.commit()

print("Business database created successfully!")

for table in [
    "customers",
    "products",
    "orders",
    "order_items",
    "payments"
]:
    count = cursor.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]
    print(f"{table}: {count} records")

conn.close()
