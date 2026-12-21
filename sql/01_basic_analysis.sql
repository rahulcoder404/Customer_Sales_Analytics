-- 1. Total Records
SELECT COUNT(*) AS total_records
FROM sales;


-- 2. Total Unique Customers
SELECT COUNT(DISTINCT "Customer ID") AS total_customers
FROM sales;


-- 3. Total Unique Products
SELECT COUNT(DISTINCT StockCode) AS total_products
FROM sales;


-- 4. Total Countries
SELECT COUNT(DISTINCT Country) AS total_countries
FROM sales;