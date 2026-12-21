import pandas as pd
from pathlib import Path

# Project path
BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "data" / "raw" / "online_retail_II.xlsx"

# Load dataset
df = pd.read_excel(file_path)

print("Original Dataset Shape:", df.shape)

# 1. Remove exact duplicate rows
df = df.drop_duplicates()

# 2. Remove rows with missing descriptions
df = df.dropna(subset=["Description"])

# 3. Remove invalid records with zero quantity
df = df[df["Quantity"] != 0]

# 4. Remove invalid records with negative price
df = df[df["Price"] >= 0]

# 5. Clean text columns
df["Description"] = df["Description"].str.strip()
df["Country"] = df["Country"].str.strip()

# 6. Check remaining missing values
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# 7. Check cleaned dataset
print("\nCleaned Dataset Shape:", df.shape)

# 8. Save cleaned dataset
output_path = BASE_DIR / "data" / "cleaned" / "cleaned_sales.csv"

output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("File Location:", output_path)
