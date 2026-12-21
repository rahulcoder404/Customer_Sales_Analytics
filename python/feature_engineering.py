import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Input file
input_file = BASE_DIR / "data" / "cleaned" / "cleaned_sales.csv"

# Output file
output_file = BASE_DIR / "data" / "cleaned" / "feature_engineered_sales.csv"

# Load dataset
df = pd.read_csv(input_file)

# Convert InvoiceDate into datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Create new columns
df["TotalSales"] = df["Quantity"] * df["Price"]

df["Year"] = df["InvoiceDate"].dt.year
df["Month"] = df["InvoiceDate"].dt.month
df["MonthName"] = df["InvoiceDate"].dt.month_name()
df["Day"] = df["InvoiceDate"].dt.day
df["DayName"] = df["InvoiceDate"].dt.day_name()
df["Hour"] = df["InvoiceDate"].dt.hour

# Categorize transactions
df["RevenueCategory"] = df["TotalSales"].apply(
    lambda x: "Return" if x < 0 else "Sale"
)

# Save processed dataset
df.to_csv(output_file, index=False)

# Display results
print("FEATURE ENGINEERING COMPLETED!")

print("\nDataset Shape:")
print(df.shape)

print("\nNew Columns:")
print([
    "TotalSales",
    "Year",
    "Month",
    "MonthName",
    "Day",
    "DayName",
    "Hour",
    "RevenueCategory"
])

print("\nSample Data:")
print(df.head())

print("\nRevenue Category Count:")
print(df["RevenueCategory"].value_counts())

print("\nSaved File:")
print(output_file)