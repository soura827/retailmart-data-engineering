
import csv
from pathlib import Path
from datetime import datetime

RAW = Path("data/raw")
PROCESSED = Path("data/processed")
PROCESSED.mkdir(parents=True, exist_ok=True)


def read_csv(filename):
    with open(RAW / filename, "r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def save_csv(filename, rows, columns):
    with open(PROCESSED / filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


# 1. Extract source data
customers = read_csv("customers.csv")
products = read_csv("products.csv")
orders = read_csv("orders.csv")

# 2. Remove duplicate records
customers = list({r["customer_id"]: r for r in customers}.values())
products = list({r["product_id"]: r for r in products}.values())
orders = list({r["order_id"]: r for r in orders}.values())

# 3. Create lookup dictionaries
customer_ids = {r["customer_id"] for r in customers}
product_lookup = {r["product_id"]: r for r in products}

# 4. Clean and transform orders
clean_orders = []

for order in orders:
    if order["customer_id"] not in customer_ids:
        continue

    product = product_lookup.get(order["product_id"])
    if not product:
        continue

    try:
        quantity = int(order["quantity"])
        price = float(product["price"])
        datetime.strptime(order["order_date"], "%Y-%m-%d")
    except (ValueError, TypeError):
        continue

    if quantity <= 0 or price < 0:
        continue

    clean_orders.append({
        **order,
        "product_name": product["product_name"],
        "category": product["category"],
        "price": price,
        "total_amount": round(quantity * price, 2)
    })

# 5. Save processed data
save_csv(
    "customers_clean.csv",
    customers,
    ["customer_id", "customer_name", "email", "city"]
)

save_csv(
    "products_clean.csv",
    products,
    ["product_id", "product_name", "category", "price"]
)

order_columns = [
    "order_id", "customer_id", "product_id", "quantity",
    "order_date", "order_status", "product_name",
    "category", "price", "total_amount"
]

save_csv("orders_clean.csv", clean_orders, order_columns)

# 6. Display results
print("TRANSFORMATION COMPLETED")
print("Customers:", len(customers))
print("Products:", len(products))
print("Orders:", len(clean_orders))
print("Total processed sales:",
      round(sum(row["total_amount"] for row in clean_orders), 2))
print("Output folder:", PROCESSED)
