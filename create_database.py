
import sqlite3

# Connect to database (creates sales.db automatically)
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

# Create customers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL,
    city TEXT,
    email TEXT
)
""")

# Create orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT,
    amount REAL,
    status TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

# Insert sample customers
customers = [
    (1, "Akash", "Hyderabad", "akash@gmail.com"),
    (2, "Priya", "Chennai", "priya@gmail.com"),
    (3, "Rahul", "Bangalore", "rahul@gmail.com"),
    (4, "Sneha", "Mumbai", "sneha@gmail.com"),
    (5, "Arjun", "Hyderabad", "arjun@gmail.com"),
    (6, "Meera", "Delhi", "meera@gmail.com"),
    (7, "Kiran", "Pune", "kiran@gmail.com"),
    (8, "Ananya", "Chennai", "ananya@gmail.com"),
    (9, "Vikram", "Bangalore", "vikram@gmail.com"),
    (10, "Divya", "Hyderabad", "divya@gmail.com")
]

cursor.executemany("""
INSERT OR IGNORE INTO customers
VALUES (?, ?, ?, ?)
""", customers)

# Insert sample orders
orders = [
    (101, 1, "2026-01-10", 2500, "Delivered"),
    (102, 1, "2026-01-15", 1800, "Delivered"),
    (103, 1, "2026-02-02", 3200, "Pending"),
    (104, 2, "2026-01-12", 1500, "Delivered"),
    (105, 2, "2026-02-05", 2200, "Delivered"),
    (106, 3, "2026-01-18", 4500, "Delivered"),
    (107, 3, "2026-01-25", 1200, "Pending"),
    (108, 3, "2026-02-10", 2800, "Delivered"),
    (109, 4, "2026-01-20", 3500, "Delivered"),
    (110, 4, "2026-02-12", 1900, "Cancelled"),
    (111, 5, "2026-01-22", 5000, "Delivered"),
    (112, 5, "2026-02-15", 2700, "Delivered"),
    (113, 5, "2026-02-20", 3100, "Pending"),
    (114, 6, "2026-01-28", 1600, "Delivered"),
    (115, 7, "2026-02-01", 2400, "Delivered"),
    (116, 7, "2026-02-18", 3800, "Delivered"),
    (117, 8, "2026-02-22", 2100, "Pending"),
    (118, 9, "2026-02-25", 4200, "Delivered"),
    (119, 10, "2026-02-27", 1300, "Delivered"),
    (120, 10, "2026-03-01", 2900, "Delivered")
]

cursor.executemany("""
INSERT OR IGNORE INTO orders
VALUES (?, ?, ?, ?, ?)
""", orders)

conn.commit()

print("Database created successfully!")
print("Customers:", cursor.execute(
    "SELECT COUNT(*) FROM customers"
).fetchone()[0])

print("Orders:", cursor.execute(
    "SELECT COUNT(*) FROM orders"
).fetchone()[0])

conn.close()
