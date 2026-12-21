import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "data" / "raw" / "online_retail_II.xlsx"

# Dataset load
df = pd.read_excel(file_path)

print("Dataset loaded successfully!")

# Total records and columns
print("\nTotal Records:", len(df))
print("Total Columns:", len(df.columns))

# Duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

# Unique customers
print("\nUnique Customers:", df["Customer ID"].nunique())

# Unique products
print("\nUnique Products:", df["Description"].nunique())

# Country analysis
print("\nTotal Countries:", df["Country"].nunique())

# Quantity analysis
print("\nQuantity Statistics:")
print(df["Quantity"].describe())

# Price analysis
print("\nPrice Statistics:")
print(df["Price"].describe())

# Date range
print("\nDate Range:")
print("Start Date:", df["InvoiceDate"].min())
print("End Date:", df["InvoiceDate"].max())



# Data Quality Checks
# 1. Check negative quantities
print("\nNegative Quantity Records:")
print((df["Quantity"] < 0).sum())

# 2. Check zero quantities
print("\nZero Quantity Records:")
print((df["Quantity"] == 0).sum())

# 3. Check negative prices
print("\nNegative Price Records:")
print((df["Price"] < 0).sum())

# 4. Check zero prices
print("\nZero Price Records:")
print((df["Price"] == 0).sum())

# 5. Check missing values percentage
print("\nMissing Values Percentage:")
print((df.isnull().mean() * 100).round(2))

# 6. Check invoice numbers
print("\nSample Invoice Numbers:")
print(df["Invoice"].head(10).tolist())

# 7. Check data types
print("\nColumn Data Types:")
print(df.dtypes)