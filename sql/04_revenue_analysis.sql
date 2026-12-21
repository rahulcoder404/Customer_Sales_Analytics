-- 1. Total Revenue
SELECT
    ROUND(SUM(TotalSales), 2) AS total_revenue
FROM sales;


-- 2. Monthly Revenue
SELECT
    Year,
    Month,
    MonthName,
    ROUND(SUM(TotalSales), 2) AS monthly_revenue
FROM sales
GROUP BY Year, Month, MonthName
ORDER BY Year, Month;


-- 3. Daily Revenue
SELECT
    DayName,
    ROUND(SUM(TotalSales), 2) AS daily_revenue
FROM sales
GROUP BY DayName
ORDER BY daily_revenue DESC;


-- 4. Hourly Sales
SELECT
    Hour,
    COUNT(DISTINCT Invoice) AS total_orders,
    ROUND(SUM(TotalSales), 2) AS hourly_revenue
FROM sales
GROUP BY Hour
ORDER BY Hour;


-- 5. Average Order Value
SELECT
    ROUND(
        SUM(TotalSales) /
        NULLIF(COUNT(DISTINCT Invoice), 0),
        2
    ) AS average_order_value
FROM sales;