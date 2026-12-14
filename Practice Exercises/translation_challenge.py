import sqlite3
import pandas as pd

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()


cursor.execute("""
    CREATE TABLE sales_data(
        product TEXT NOT NULL,
        category TEXT NOT NULL,
        unit_price REAL NOT NULL,
        quantity INTEGER NOT NULL,
        quarter TEXT NOT NULL
    )
""")

sales_data = [
    ("Widget A", "Electronics", 29.99, 150, "2025-Q1"),
    ("Widget B", "Electronics", 49.99, 89, "2025-Q1"),
    ("Gadget X", "Accessories", 15.99, 300, "2025-Q1"),
    ("Widget A", "Electronics", 29.99, 200, "2025-Q2"),
    ("Gadget Y", "Accessories", 22.99, 175, "2025-Q2"),
    ("Widget C", "Electronics", 79.99, 50, "2025-Q2"),
    ("Gadget X", "Accessories", 15.99, 280, "2025-Q2"),
    ("Widget B", "Electronics", 49.99, 120, "2025-Q3"),
]

cursor.executemany(""" 
    INSERT INTO sales_data(product, category, unit_price, quantity, quarter)
    VALUES (?, ?, ?, ?, ?)
    """, sales_data)

conn.commit()



df = pd.DataFrame(sales_data, columns=["product", "category", "unit_price", "quantity", "quarter"])



# What is the total revenue (price × quantity) per product?
print("=== SQL: Total Revenue per Product ===")
cursor.execute("""
    SELECT product, SUM(unit_price * quantity) AS total_revenue
    FROM sales_data
    GROUP BY product
    ORDER BY total_revenue DESC
""")
for row in cursor.fetchall():
    print(f"  {row[0]}: ${row[1]:,.2f}")

print("\n=== pandas: Total Revenue per Product ===")
df["revenue"] = df["unit_price"] * df["quantity"]
revenue_by_product = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
for product, revenue in revenue_by_product.items():
    print(f"  {product}: ${revenue:,.2f}")


# Which quarter had the highest total quantity sold?
print("\n=== SQL: Quarter with Highest Total Quantity ===")
cursor.execute("""
    SELECT quarter, SUM(quantity) AS total_quantity
    FROM sales_data
    GROUP BY quarter
    ORDER BY total_quantity DESC
    LIMIT 1
""")
top_quarter = cursor.fetchone()
print(f"  {top_quarter[0]}: {top_quarter[1]} units")

print("\n=== pandas: Quarter with Highest Total Quantity ===")
quantity_by_quarter = df.groupby("quarter")["quantity"].sum()
best_quarter = quantity_by_quarter.idxmax()
print(f"  {best_quarter}: {quantity_by_quarter[best_quarter]} units")


# What is the average unit price per category?
print("\n=== SQL: Average Unit Price per Category ===")
cursor.execute("""
    SELECT category, ROUND(AVG(unit_price), 2) AS avg_price
    FROM sales_data
    GROUP BY category
    ORDER BY avg_price DESC
""")
for row in cursor.fetchall():
    print(f"  {row[0]}: ${row[1]:,.2f}")

print("\n=== pandas: Average Unit Price per Category ===")
avg_price_by_category = df.groupby("category")["unit_price"].mean().sort_values(ascending=False)
for category, avg_price in avg_price_by_category.items():
    print(f"  {category}: ${avg_price:,.2f}")


# Which products had total quantity over 200 across all quarters?
print("\n=== SQL: Products with Total Quantity > 200 ===")
cursor.execute("""
    SELECT product, SUM(quantity) AS total_quantity
    FROM sales_data
    GROUP BY product
    HAVING total_quantity > 200
    ORDER BY total_quantity DESC
""")
for row in cursor.fetchall():
    print(f"  {row[0]}: {row[1]} units")

print("\n=== pandas: Products with Total Quantity > 200 ===")
quantity_by_product = df.groupby("product")["quantity"].sum()
high_volume = quantity_by_product[quantity_by_product > 200].sort_values(ascending=False)
for product, total in high_volume.items():
    print(f"  {product}: {total} units")


# BONUS: Use pd.read_sql() to run one of your SQL queries and get the result as a DataFrame.
print("\n=== BONUS: pd.read_sql() - Total Revenue per Product ===")
revenue_query = """
    SELECT product, ROUND(SUM(unit_price * quantity), 2) AS total_revenue
    FROM sales_data
    GROUP BY product
    ORDER BY total_revenue DESC
"""
revenue_df = pd.read_sql(revenue_query, conn)
print(revenue_df.to_string(index=False))

conn.close()