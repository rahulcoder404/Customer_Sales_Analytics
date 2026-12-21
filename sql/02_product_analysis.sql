-- 1. Top 10 Selling Products by Quantity
SELECT
    StockCode,
    Description,
    SUM(Quantity) AS total_quantity
FROM sales
GROUP BY StockCode, Description
HAVING SUM(Quantity) > 0
ORDER BY total_quantity DESC
LIMIT 10;


-- 2. Top 10 Products by Revenue
SELECT
    StockCode,
    Description,
    ROUND(SUM(TotalSales), 2) AS total_revenue
FROM sales
GROUP BY StockCode, Description
ORDER BY total_revenue DESC
LIMIT 10;


-- 3. Product-wise Total Transactions
SELECT
    StockCode,
    COUNT(*) AS total_transactions
FROM sales
GROUP BY StockCode
ORDER BY total_transactions DESC
LIMIT 10;


-- 4. Products with Negative Quantity
SELECT
    StockCode,
    Description,
    SUM(ABS(Quantity)) AS returned_quantity
FROM sales
WHERE Quantity < 0
GROUP BY StockCode, Description
ORDER BY returned_quantity DESC
LIMIT 10;


-- 5. Total Unique Products
SELECT
    COUNT(DISTINCT StockCode) AS unique_products
FROM sales;