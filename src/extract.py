
import csv

# Source file paths
customers_path = "data/raw/customers.csv"
products_path = "data/raw/products.csv"
orders_path = "data/raw/orders.csv"

# Function to extract CSV data
def extract_data(file_path):
    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)

# Extract datasets
customers = extract_data(customers_path)
products = extract_data(products_path)
orders = extract_data(orders_path)

# Display extracted data
print("CUSTOMERS DATA")
print(customers)

print("\nPRODUCTS DATA")
print(products)

print("\nORDERS DATA")
print(orders)

# Record counts
print("\nRECORD COUNTS")
print("Customers:", len(customers))
print("Products:", len(products))
print("Orders:", len(orders))
