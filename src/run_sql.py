
import sqlite3
from pathlib import Path

project = Path(__file__).resolve().parent.parent
connection = sqlite3.connect(project / "retailmart.db")

query = """
SELECT
    c.city,
    COUNT(o.order_id) AS total_orders,
    SUM(CAST(o.total_amount AS REAL)) AS completed_sales
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
WHERE o.order_status = 'Completed'
GROUP BY c.city
ORDER BY completed_sales DESC;
"""

cursor = connection.cursor()
cursor.execute(query)

print("CITY-WISE COMPLETED SALES REPORT")
print("-" * 65)

for row in cursor.fetchall():
    print(row)

connection.close()
