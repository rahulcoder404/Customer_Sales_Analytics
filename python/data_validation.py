import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "data" / "cleaned" / "cleaned_sales.csv"

# Load cleaned data
df = pd.read_csv(file_path)

print("DATA VALIDATION REPORT")

# 1. Dataset shape
print("\nDataset Shape:")
print(df.shape)

# 2. Duplicate check
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 3. Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 4. Negative price check
print("\nNegative Prices:")
print((df["Price"] < 0).sum())

# 5. Negative quantity check
print("\nNegative Quantities:")
print((df["Quantity"] < 0).sum())

# 6. Zero quantity check
print("\nZero Quantities:")
print((df["Quantity"] == 0).sum())

# 7. Date conversion
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("\nDate Data Type:")
print(df["InvoiceDate"].dtype)

print("\nDATA VALIDATION COMPLETED!")