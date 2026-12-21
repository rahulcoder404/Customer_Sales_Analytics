import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project Directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset Path
DATA_PATH = BASE_DIR / "data" / "cleaned" / "feature_engineered_sales.csv"

# Load Dataset
df = pd.read_csv(DATA_PATH)

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Display Dataset Information
print("DATA VISUALIZATION PROJECT")

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Columns:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Loaded Successfully!")

# ==================================
# 1. MONTHLY REVENUE TREND
# ==================================

df["YearMonth"] = df["InvoiceDate"].dt.to_period("M")

monthly_revenue = df.groupby("YearMonth")["TotalSales"].sum()

plt.figure(figsize=(12, 6))

sns.lineplot(
    x=monthly_revenue.index.astype(str),
    y=monthly_revenue.values,
    marker="o"
)

plt.title("Monthly Revenue Trend", fontsize=16)
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.savefig(BASE_DIR / "monthly_revenue.png")

plt.show()

print("\nMonthly Revenue Graph Created Successfully!")


# ==================================
# 2. TOP 10 PRODUCTS BY REVENUE
# ==================================

top_products = (
    df.groupby("Description")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values(ascending=True)
)

plt.figure(figsize=(12, 7))

sns.barplot(
    x=top_products.values,
    y=top_products.index
)

plt.title("Top 10 Products by Revenue", fontsize=16)
plt.xlabel("Revenue (£)")
plt.ylabel("Product")

plt.tight_layout()

plt.savefig(BASE_DIR / "top_10_products.png")

plt.show()

print("\nTop 10 Products Graph Created Successfully!")


# ==================================
# 3. TOP 10 CUSTOMERS BY REVENUE
# ==================================

customer_revenue = (
    df.dropna(subset=["Customer ID"])
    .groupby("Customer ID")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values(ascending=True)
)

plt.figure(figsize=(12, 7))

sns.barplot(
    x=customer_revenue.values,
    y=customer_revenue.index.astype(str)
)

plt.title("Top 10 Customers by Revenue", fontsize=16)
plt.xlabel("Revenue (£)")
plt.ylabel("Customer ID")

plt.tight_layout()

plt.savefig(BASE_DIR / "top_10_customers.png")

plt.show()

print("\nTop 10 Customers Graph Created Successfully!")


# ==================================
# 4. TOP 10 COUNTRIES BY REVENUE
# ==================================

country_revenue = (
    df.groupby("Country")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values(ascending=True)
)

plt.figure(figsize=(12, 7))

sns.barplot(
    x=country_revenue.values,
    y=country_revenue.index
)

plt.title("Top 10 Countries by Revenue", fontsize=16)
plt.xlabel("Revenue (£)")
plt.ylabel("Country")

plt.tight_layout()

plt.savefig(BASE_DIR / "top_10_countries.png")

plt.show()

print("\nTop 10 Countries Graph Created Successfully!")


# ==================================
# 5. SALES BY HOUR
# ==================================

hourly_sales = (
    df.groupby("Hour")["TotalSales"]
    .sum()
    .sort_index()
)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=hourly_sales.index,
    y=hourly_sales.values
)

plt.title("Sales Revenue by Hour", fontsize=16)
plt.xlabel("Hour of Day")
plt.ylabel("Revenue (£)")

plt.xticks(range(0, 24))
plt.grid(axis="y")

plt.tight_layout()

plt.savefig(BASE_DIR / "hourly_sales.png")

plt.show()

print("\nHourly Sales Graph Created Successfully!")


# ==================================
# 6. REVENUE DISTRIBUTION
# ==================================

plt.figure(figsize=(12, 6))

sns.histplot(
    data=df,
    x="TotalSales",
    bins=100,
    kde=True
)

plt.title("Revenue Distribution", fontsize=16)
plt.xlabel("Revenue (£)")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig(BASE_DIR / "revenue_distribution.png")

plt.show()

print("\nRevenue Distribution Graph Created Successfully!")