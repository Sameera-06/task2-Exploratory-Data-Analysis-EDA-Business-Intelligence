import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv(
    "superstore_clean.csv",
    encoding="latin1"
)

# Save UTF-8 Version (Optional)
df.to_csv(
    "superstore_clean.csv",
    index=False,
    encoding="utf-8"
)

print("\n===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== SHAPE =====")
print(df.shape)

print("\n===== COLUMNS =====")
print(df.columns)

print("\n===== INFO =====")
print(df.info())

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== NUMERIC SUMMARY =====")
print(df.describe())

numeric = [
    "Sales",
    "Profit",
    "Discount",
    "Quantity",
    "Shipping.Cost"
]

print("\n===== SELECTED NUMERIC COLUMNS =====")
print(df[numeric].describe())

print("\n===== OBJECT COLUMNS SUMMARY =====")
print(df.describe(include="object"))

# -----------------------------
# Histogram of Numeric Columns
# -----------------------------
df[
    [
        "Sales",
        "Profit",
        "Discount",
        "Quantity",
        "Shipping.Cost"
    ]
].hist(figsize=(12, 8))

plt.tight_layout()
plt.show()

# -----------------------------
# Sales Distribution
# -----------------------------
plt.figure(figsize=(10, 5))

sns.histplot(
    df["Sales"],
    bins=30,
    kde=True
)

plt.title("Sales Distribution")
plt.show()

# -----------------------------
# Category Distribution
# -----------------------------
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Category"
)

plt.title("Category Distribution")
plt.show()

# -----------------------------
# Customer Segment Distribution
# -----------------------------
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Segment"
)

plt.title("Customer Segment Distribution")
plt.show()

# -----------------------------
# Orders by Region
# -----------------------------
plt.figure(figsize=(12, 6))

sns.countplot(
    data=df,
    x="Region"
)

plt.xticks(rotation=90)
plt.title("Orders by Region")
plt.show()

# -----------------------------
# Top 10 Countries
# -----------------------------
top_country = (
    df["Country"]
    .value_counts()
    .head(10)
)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_country.values,
    y=top_country.index
)

plt.title("Top 10 Countries")
plt.show()

# -----------------------------
# Correlation Heatmap
# -----------------------------
plt.figure(figsize=(8, 6))

sns.heatmap(
    df[["Sales", "Profit", "Discount", "Quantity", "Shipping.Cost"]].corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")
plt.show()

# -----------------------------
# Top 10 Products by Sales
# -----------------------------
top_products = (
    df.groupby("Product.Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_products.values,
    y=top_products.index
)

plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.ylabel("Product")
plt.show()

# -----------------------------
# Top 10 Customers by Sales
# -----------------------------
top_customers = (
    df.groupby("Customer.Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_customers.values,
    y=top_customers.index
)

plt.title("Top 10 Customers by Sales")
plt.xlabel("Sales")
plt.ylabel("Customer")
plt.show()

# -----------------------------
# Sales by Category
# -----------------------------
category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))

sns.barplot(
    x=category_sales.index,
    y=category_sales.values
)

plt.title("Sales by Category")
plt.show()

# -----------------------------
# Profit by Category
# -----------------------------
category_profit = (
    df.groupby("Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))

sns.barplot(
    x=category_profit.index,
    y=category_profit.values
)

plt.title("Profit by Category")
plt.show()

# -----------------------------
# Sales by Segment
# -----------------------------
segment_sales = (
    df.groupby("Segment")["Sales"]
    .sum()
)

plt.figure(figsize=(8, 5))

sns.barplot(
    x=segment_sales.index,
    y=segment_sales.values
)

plt.title("Sales by Segment")
plt.show()

# -----------------------------
# Profit Distribution
# -----------------------------
plt.figure(figsize=(10, 5))

sns.boxplot(
    x=df["Profit"]
)

plt.title("Profit Distribution")
plt.show()

# -----------------------------
# Sales vs Profit
# -----------------------------
plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="Sales",
    y="Profit",
    alpha=0.6
)

plt.title("Sales vs Profit")
plt.show()

# -----------------------------
# Sales by Market
# -----------------------------
market_sales = (
    df.groupby("Market")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 5))

sns.barplot(
    x=market_sales.index,
    y=market_sales.values
)

plt.xticks(rotation=45)
plt.title("Sales by Market")
plt.show()

# -----------------------------
# Top 10 States by Sales
# -----------------------------
top_states = (
    df.groupby("State")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_states.values,
    y=top_states.index
)

plt.title("Top 10 States by Sales")
plt.show()

# -----------------------------
# Quantity by Category
# -----------------------------
quantity_category = (
    df.groupby("Category")["Quantity"]
    .sum()
)

plt.figure(figsize=(8, 5))

sns.barplot(
    x=quantity_category.index,
    y=quantity_category.values
)

plt.title("Quantity Sold by Category")
plt.show()

# -----------------------------
# Shipping Cost Distribution
# -----------------------------
plt.figure(figsize=(10, 5))

sns.histplot(
    df["Shipping.Cost"],
    bins=30,
    kde=True
)

plt.title("Shipping Cost Distribution")
plt.show()