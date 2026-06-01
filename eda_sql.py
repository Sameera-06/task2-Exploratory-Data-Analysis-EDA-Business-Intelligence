import pandas as pd
import sqlite3

# ==========================
# Load Dataset
# ==========================
df = pd.read_csv("superstore_clean.csv", encoding="utf-8")

print("\nDataset Loaded Successfully!\n")

# Display Column Names
print("Columns in Dataset:")
print(df.columns.tolist())

# ==========================
# Create SQLite Database
# ==========================
conn = sqlite3.connect("superstore.db")

# Store CSV data into SQL table
df.to_sql("superstore", conn, if_exists="replace", index=False)

print("\nData Imported into SQLite Successfully!\n")

# ==========================
# BUSINESS QUESTION 1
# Top 5 Products by Revenue
# ==========================
print("=" * 60)
print("QUESTION 1: Top 5 Products by Revenue")
print("=" * 60)

query1 = """
SELECT [Product.Name],
       ROUND(SUM(Sales),2) AS Total_Revenue
FROM superstore
GROUP BY [Product.Name]
ORDER BY Total_Revenue DESC
LIMIT 5;
"""

print(pd.read_sql(query1, conn))

# ==========================
# BUSINESS QUESTION 2
# Top 5 Customers by Sales
# ==========================
print("\n" + "=" * 60)
print("QUESTION 2: Top 5 Customers by Sales")
print("=" * 60)

query2 = """
SELECT [Customer.Name],
       ROUND(SUM(Sales),2) AS Total_Sales
FROM superstore
GROUP BY [Customer.Name]
ORDER BY Total_Sales DESC
LIMIT 5;
"""

print(pd.read_sql(query2, conn))

# ==========================
# BUSINESS QUESTION 3
# Revenue by Category
# ==========================
print("\n" + "=" * 60)
print("QUESTION 3: Revenue by Category")
print("=" * 60)

query3 = """
SELECT Category,
       ROUND(SUM(Sales),2) AS Revenue
FROM superstore
GROUP BY Category
ORDER BY Revenue DESC;
"""

print(pd.read_sql(query3, conn))

# ==========================
# BUSINESS QUESTION 4
# Profit by Category
# ==========================
print("\n" + "=" * 60)
print("QUESTION 4: Profit by Category")
print("=" * 60)

query4 = """
SELECT Category,
       ROUND(SUM(Profit),2) AS Total_Profit
FROM superstore
GROUP BY Category
ORDER BY Total_Profit DESC;
"""

print(pd.read_sql(query4, conn))

# ==========================
# BUSINESS QUESTION 5
# Top 10 Cities by Sales
# ==========================
print("\n" + "=" * 60)
print("QUESTION 5: Top 10 Cities by Sales")
print("=" * 60)

query5 = """
SELECT City,
       ROUND(SUM(Sales),2) AS Total_Sales
FROM superstore
GROUP BY City
ORDER BY Total_Sales DESC
LIMIT 10;
"""

print(pd.read_sql(query5, conn))

# ==========================
# BUSINESS QUESTION 6
# Sales by Region
# ==========================
print("\n" + "=" * 60)
print("QUESTION 6: Sales by Region")
print("=" * 60)

query6 = """
SELECT Region,
       ROUND(SUM(Sales),2) AS Total_Sales
FROM superstore
GROUP BY Region
ORDER BY Total_Sales DESC;
"""

print(pd.read_sql(query6, conn))

# ==========================
# BUSINESS QUESTION 7
# Average Discount by Category
# ==========================
print("\n" + "=" * 60)
print("QUESTION 7: Average Discount by Category")
print("=" * 60)

query7 = """
SELECT Category,
       ROUND(AVG(Discount),2) AS Avg_Discount
FROM superstore
GROUP BY Category
ORDER BY Avg_Discount DESC;
"""

print(pd.read_sql(query7, conn))

# ==========================
# Close Connection
# ==========================
conn.close()

print("\n" + "=" * 60)
print("SQL ANALYSIS COMPLETED SUCCESSFULLY")
print("=" * 60)