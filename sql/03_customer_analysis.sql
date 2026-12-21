-- 1. Top 10 Customers by Revenue

SELECT
    "Customer ID",
    ROUND(SUM(TotalSales), 2) AS total_revenue
FROM sales
WHERE "Customer ID" IS NOT NULL
GROUP BY "Customer ID"
ORDER BY total_revenue DESC
LIMIT 10;


-- 2. Top 10 Customers by Orders

SELECT
    "Customer ID",
    COUNT(DISTINCT Invoice) AS total_orders
FROM sales
WHERE "Customer ID" IS NOT NULL
GROUP BY "Customer ID"
ORDER BY total_orders DESC
LIMIT 10;


-- 3. Customer-wise Total Quantity

SELECT
    "Customer ID",
    SUM(Quantity) AS total_quantity
FROM sales
WHERE "Customer ID" IS NOT NULL
GROUP BY "Customer ID"
ORDER BY total_quantity DESC
LIMIT 10;


-- 4. Repeat Customers

SELECT
    COUNT(*) AS repeat_customers
FROM (
    SELECT "Customer ID"
    FROM sales
    WHERE "Customer ID" IS NOT NULL
    GROUP BY "Customer ID"
    HAVING COUNT(DISTINCT Invoice) > 1
) AS customer_orders;


-- 5. Total Unique Customers

SELECT
    COUNT(DISTINCT "Customer ID") AS total_customers
FROM sales;