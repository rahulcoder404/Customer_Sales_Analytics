-- 1. Country-wise Revenue

SELECT
    Country,
    ROUND(SUM(TotalSales), 2) AS total_revenue
FROM sales
GROUP BY Country
ORDER BY total_revenue DESC;


-- 2. Country-wise Orders

SELECT
    Country,
    COUNT(DISTINCT Invoice) AS total_orders
FROM sales
GROUP BY Country
ORDER BY total_orders DESC;


-- 3. Country-wise Customers

SELECT
    Country,
    COUNT(DISTINCT "Customer ID") AS total_customers
FROM sales
GROUP BY Country
ORDER BY total_customers DESC;


-- 4. Top 10 Countries by Revenue

SELECT
    Country,
    ROUND(SUM(TotalSales), 2) AS total_revenue
FROM sales
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 10;


-- 5. Country-wise Average Order Value

SELECT
    Country,
    ROUND(
        SUM(TotalSales) /
        NULLIF(COUNT(DISTINCT Invoice), 0),
        2
    ) AS average_order_value
FROM sales
GROUP BY Country
ORDER BY average_order_value DESC;