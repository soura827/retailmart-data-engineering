
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Read raw CSV files
customers = pd.read_csv(RAW_DIR / "customers.csv")
products = pd.read_csv(RAW_DIR / "products.csv")
orders = pd.read_csv(RAW_DIR / "orders.csv")

print("Raw data loaded successfully!")

# Remove duplicate records
customers = customers.drop_duplicates()
products = products.drop_duplicates()
orders = orders.drop_duplicates()

# Remove rows with missing values
customers = customers.dropna()
products = products.dropna()
orders = orders.dropna()

# Validate customer references
orders = orders[
    orders["customer_id"].isin(customers["customer_id"])
]

# Validate product references
orders = orders[
    orders["product_id"].isin(products["product_id"])
]

# Join orders with product prices
orders = orders.merge(
    products[["product_id", "price"]],
    on="product_id",
    how="left"
)

# Calculate total order amount
orders["total_amount"] = (
    orders["quantity"] * orders["price"]
)

# Save cleaned data
customers.to_csv(PROCESSED_DIR / "customers_clean.csv", index=False)
products.to_csv(PROCESSED_DIR / "products_clean.csv", index=False)
orders.to_csv(PROCESSED_DIR / "orders_clean.csv", index=False)

print("Data transformation completed!")
print("Customers:", len(customers))
print("Products:", len(products))
print("Orders:", len(orders))
print("Processed files saved successfully!")
