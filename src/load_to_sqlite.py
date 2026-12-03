
import csv
import sqlite3
from pathlib import Path

project = Path(__file__).resolve().parent.parent
db_path = project / "retailmart.db"

connection = sqlite3.connect(db_path)
cursor = connection.cursor()

tables = {
    "customers": project / "data/processed/customers_clean.csv",
    "products": project / "data/processed/products_clean.csv",
    "orders": project / "data/processed/orders_clean.csv"
}

for table_name, file_path in tables.items():
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        columns = reader.fieldnames
        rows = list(reader)

    column_sql = ", ".join(f'"{col}" TEXT' for col in columns)
    placeholders = ", ".join("?" for _ in columns)

    cursor.execute(f'CREATE TABLE IF NOT EXISTS "{table_name}" ({column_sql})')
    cursor.execute(f'DELETE FROM "{table_name}"')

    cursor.executemany(
        f'INSERT INTO "{table_name}" VALUES ({placeholders})',
        [[row[col] for col in columns] for row in rows]
    )

    print(f"{table_name}: {len(rows)} records loaded")

connection.commit()
connection.close()

print("SQLite database created successfully!")
