
import csv
from pathlib import Path
from collections import defaultdict

PROCESSED = Path("data/processed")
GOLD = Path("data/gold")
GOLD.mkdir(parents=True, exist_ok=True)


def read_csv(filename):
    with open(PROCESSED / filename, "r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def save_csv(filename, rows, columns):
    with open(GOLD / filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


# 1. Read Silver layer data
orders = read_csv("orders_clean.csv")
customers = read_csv("customers_clean.csv")

# 2. Create customer-to-city lookup
customer_city = {
    customer["customer_id"]: customer["city"]
    for customer in customers
}

# 3. Calculate sales by product
product_sales = defaultdict(
    lambda: {"total_orders": 0, "total_quantity": 0, "total_sales": 0.0}
)

for order in orders:
    product = order["product_name"]
    product_sales[product]["total_orders"] += 1
    product_sales[product]["total_quantity"] += int(order["quantity"])
    product_sales[product]["total_sales"] += float(order["total_amount"])

product_summary = []

for product, values in product_sales.items():
    product_summary.append({
        "product_name": product,
        "total_orders": values["total_orders"],
        "total_quantity": values["total_quantity"],
        "total_sales": round(values["total_sales"], 2)
    })

product_summary.sort(
    key=lambda row: row["total_sales"],
    reverse=True
)

# 4. Calculate sales by city
city_sales = defaultdict(
    lambda: {"total_orders": 0, "total_sales": 0.0}
)

for order in orders:
    city = customer_city.get(order["customer_id"])

    if city is None:
        continue

    city_sales[city]["total_orders"] += 1
    city_sales[city]["total_sales"] += float(order["total_amount"])

city_summary = []

for city, values in city_sales.items():
    city_summary.append({
        "city": city,
        "total_orders": values["total_orders"],
        "total_sales": round(values["total_sales"], 2)
    })

city_summary.sort(
    key=lambda row: row["total_sales"],
    reverse=True
)

# 5. Save Gold datasets
save_csv(
    "sales_by_product.csv",
    product_summary,
    ["product_name", "total_orders", "total_quantity", "total_sales"]
)

save_csv(
    "sales_by_city.csv",
    city_summary,
    ["city", "total_orders", "total_sales"]
)

print("GOLD LAYER CREATED SUCCESSFULLY")
print("Product summary records:", len(product_summary))
print("City summary records:", len(city_summary))
print("Total sales:", round(sum(
    float(order["total_amount"]) for order in orders
), 2))
print("Output folder:", GOLD)
