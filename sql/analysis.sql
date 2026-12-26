-- 1. Clean data: keep one row per order_id and only valid values
DROP VIEW IF EXISTS orders_clean;
CREATE VIEW orders_clean AS
SELECT DISTINCT *, quantity*unit_price*(1-discount_pct/100.0) AS revenue
FROM orders_raw
WHERE quantity>0 AND unit_price>0 AND region<>'';

-- 2. Headline KPIs
SELECT ROUND(SUM(revenue)) AS revenue, COUNT(*) AS orders,
 ROUND(SUM(revenue)/COUNT(*)) AS aov,
 ROUND(100.0*COUNT(*)/(SELECT SUM(leads) FROM leads),2) AS conversion_pct
FROM orders_clean;

-- 3. Region performance
WITH l AS (SELECT region, SUM(leads) AS leads FROM leads GROUP BY region)
SELECT o.region, ROUND(SUM(revenue)) AS revenue, ROUND(SUM(revenue)/COUNT(*)) AS aov,
 ROUND(100.0*COUNT(*)/l.leads,2) AS conversion_pct
FROM orders_clean o JOIN l ON l.region=o.region
GROUP BY o.region ORDER BY revenue DESC;

-- 4. Product performance
SELECT product, COUNT(*) AS orders, ROUND(SUM(revenue)) AS revenue
FROM orders_clean GROUP BY product ORDER BY revenue DESC;

-- 5. Monthly trend
SELECT substr(order_date,1,7) AS month, ROUND(SUM(revenue)) AS revenue
FROM orders_clean GROUP BY month ORDER BY month;
