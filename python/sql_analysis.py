import duckdb
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset path
file_path = BASE_DIR / "data" / "cleaned" / "feature_engineered_sales.csv"

# Connect DuckDB
con = duckdb.connect(
    str(BASE_DIR / "sales_analytics.duckdb")
)

# Create table
con.execute(f"""
    CREATE OR REPLACE TABLE sales AS
    SELECT *
    FROM read_csv_auto('{file_path.as_posix()}')
""")

# SQL file path
sql_file = BASE_DIR / "sql" / "01_basic_analysis.sql"

# Read SQL queries
with open(sql_file, "r", encoding="utf-8") as file:
    sql_queries = file.read()

# Execute SQL queries separately
queries = [
    query.strip()
    for query in sql_queries.split(";")
    if query.strip()
]

print("\n========== BASIC SQL ANALYSIS ==========")

for i, query in enumerate(queries, start=1):
    print(f"\nQuery {i} Result:")
    result = con.execute(query).fetchdf()
    print(result)

# Product Analysis SQL file
product_sql_file = BASE_DIR / "sql" / "02_product_analysis.sql"

with open(product_sql_file, "r", encoding="utf-8") as file:
    product_sql_queries = file.read()

product_queries = [
    query.strip()
    for query in product_sql_queries.split(";")
    if query.strip()
]

print("\n========== PRODUCT ANALYSIS ==========")

for i, query in enumerate(product_queries, start=1):
    print(f"\nProduct Query {i} Result:")
    result = con.execute(query).fetchdf()
    print(result)

# Check total records
result = con.execute("""
    SELECT COUNT(*) AS total_records
    FROM sales
""").fetchdf()

print("SQL ANALYTICS STARTED!")
print("\nTotal Records:")
print(result)


# Customer Analysis
customer_sql_file = BASE_DIR / "sql" / "03_customer_analysis.sql"

with open(customer_sql_file, "r", encoding="utf-8") as file:
    customer_sql_queries = file.read()

customer_queries = [
    query.strip()
    for query in customer_sql_queries.split(";")
    if query.strip()
]

print("\n========== CUSTOMER ANALYSIS ==========")

for i, query in enumerate(customer_queries, start=1):
    print(f"\nCustomer Query {i} Result:")
    result = con.execute(query).fetchdf()
    print(result)


# Revenue Analysis SQL file
revenue_sql_file = BASE_DIR / "sql" / "04_revenue_analysis.sql"

with open(revenue_sql_file, "r", encoding="utf-8") as file:
    revenue_sql_queries = file.read()

revenue_queries = [
    query.strip()
    for query in revenue_sql_queries.split(";")
    if query.strip()
]

print("\n========== REVENUE ANALYSIS ==========")

for i, query in enumerate(revenue_queries, start=1):
    print(f"\nRevenue Query {i} Result:")
    result = con.execute(query).fetchdf()
    print(result)


# Country Analysis SQL file
country_sql_file = BASE_DIR / "sql" / "05_country_analysis.sql"

with open(country_sql_file, "r", encoding="utf-8") as file:
    country_sql_queries = file.read()

country_queries = [
    query.strip()
    for query in country_sql_queries.split(";")
    if query.strip()
]

print("\n========== COUNTRY ANALYSIS ==========")

for i, query in enumerate(country_queries, start=1):
    print(f"\nCountry Query {i} Result:")
    result = con.execute(query).fetchdf()
    print(result)


con.close()