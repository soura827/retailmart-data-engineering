
import csv
from datetime import datetime

def read_csv(file_path):
    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

# Extract source data
customers = read_csv("data/raw/customers.csv")
products = read_csv("data/raw/products.csv")
orders = read_csv("data/raw/orders.csv")

# Create reference ID sets
customer_ids = {row["customer_id"] for row in customers}
product_ids = {row["product_id"] for row in products}

# Track duplicate order IDs
order_ids = [row["order_id"] for row in orders]
duplicate_orders = len(order_ids) - len(set(order_ids))

# Check missing values
missing_values = 0

for row in customers + products + orders:
    missing_values += sum(
        1 for value in row.values()
        if value is None or value.strip() == ""
    )

# Check invalid references
invalid_customers = [
    row["order_id"] for row in orders
    if row["customer_id"] not in customer_ids
]

invalid_products = [
    row["order_id"] for row in orders
    if row["product_id"] not in product_ids
]

# Check quantities
invalid_quantities = [
    row["order_id"] for row in orders
    if int(row["quantity"]) <= 0
]

# Check dates
invalid_dates = []

for row in orders:
    try:
        datetime.strptime(row["order_date"], "%Y-%m-%d")
    except ValueError:
        invalid_dates.append(row["order_id"])

# Display validation results
print("DATA QUALITY REPORT")
print("-------------------")
print("Duplicate orders:", duplicate_orders)
print("Missing values:", missing_values)
print("Invalid customer references:", invalid_customers)
print("Invalid product references:", invalid_products)
print("Invalid quantities:", invalid_quantities)
print("Invalid dates:", invalid_dates)
