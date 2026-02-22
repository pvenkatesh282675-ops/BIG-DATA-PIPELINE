import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to SQLite
conn = sqlite3.connect("sales.db")

# Run SQL aggregation
df = pd.read_sql("""
SELECT category,
       SUM(price * quantity) AS total_sales
FROM sales
GROUP BY category
""", conn)

conn.close()

print(df)  # optional, shows table

# Plot graph
plt.figure()
plt.bar(df["category"], df["total_sales"])
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.show()