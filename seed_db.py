import sqlite3

conn = sqlite3.connect("shop.db")
cursor = conn.cursor()

cursor.executemany("INSERT INTO customers (name, email, city) VALUES (?, ?, ?)", [
    ("Alice", "alice@email.com", "New York"),
    ("Bob", "bob@email.com", "Chicago"),
    ("Carol", "carol@email.com", "New York"),
    ("Dave", "dave@email.com", "Austin"),
    ("Eve", "eve@email.com", "Chicago"),
])

cursor.executemany("INSERT INTO products (name, category, price) VALUES (?, ?, ?)", [
    ("Laptop", "Electronics", 999.99),
    ("Phone", "Electronics", 599.99),
    ("Desk", "Furniture", 299.99),
    ("Chair", "Furniture", 199.99),
    ("Headphones", "Electronics", 149.99),
])

cursor.executemany("INSERT INTO orders (customer_id, product_id, quantity, order_date) VALUES (?, ?, ?, ?)", [
    (1, 1, 1, "2024-05-10"),
    (2, 3, 2, "2024-05-15"),
    (3, 2, 1, "2024-05-20"),
    (4, 5, 3, "2024-06-01"),
    (5, 4, 1, "2024-06-03"),
    (1, 2, 1, "2024-06-05"),
])

conn.commit()
conn.close()
print("Database seeded!")