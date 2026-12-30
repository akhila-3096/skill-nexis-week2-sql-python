-- ============================================================================
-- Skill Nexis Data Analyst Internship - Week 2: SQL for Data Analysis
-- Student : Akhila Suda
-- Dataset : Global Superstore (51,290 order lines, 2012-2015)
-- Tables  : orders, returns, people  (built from data/*.csv by run_sql.py)
-- Topics  : SELECT, WHERE, GROUP BY, ORDER BY, SUM / AVG / COUNT,
--           JOIN, subqueries, CASE
-- ============================================================================


-- ----------------------------------------------------------------------------
-- Q1. Basic SELECT: look at the first 10 rows of the orders table
-- ----------------------------------------------------------------------------
SELECT "Order ID", "Order Date", "Customer Name", Segment, Category,
       "Sub-Category", Sales, Quantity, Profit
FROM orders
LIMIT 10;


-- ----------------------------------------------------------------------------
-- Q2. WHERE: high-value Technology orders (Sales above 1000)
-- ----------------------------------------------------------------------------
SELECT "Order ID", "Customer Name", "Product Name", Sales, Profit
FROM orders
WHERE Category = 'Technology' AND Sales > 1000
ORDER BY Sales DESC
LIMIT 10;


-- ----------------------------------------------------------------------------
-- Q3. WHERE + ORDER BY: loss-making orders in 2015, biggest loss first
-- ----------------------------------------------------------------------------
SELECT "Order ID", "Customer Name", Category, Sales, Profit
FROM orders
WHERE Year = 2015 AND Profit < 0
ORDER BY Profit ASC
LIMIT 10;


-- ----------------------------------------------------------------------------
-- Q4. COUNT / SUM / AVG: overall summary of the whole dataset
-- ----------------------------------------------------------------------------
SELECT COUNT(*)                    AS total_order_lines,
       COUNT(DISTINCT "Order ID")  AS total_orders,
       COUNT(DISTINCT "Customer ID") AS total_customers,
       ROUND(SUM(Sales), 2)        AS total_revenue,
       ROUND(SUM(Profit), 2)       AS total_profit,
       SUM(Quantity)               AS total_quantity
FROM orders;


-- ----------------------------------------------------------------------------
-- Q5. Average Order Value (AOV) overall
--     AOV = total revenue / number of distinct orders
-- ----------------------------------------------------------------------------
SELECT ROUND(SUM(Sales) / COUNT(DISTINCT "Order ID"), 2) AS avg_order_value,
       ROUND(AVG(Sales), 2)                              AS avg_order_line_value
FROM orders;


-- ----------------------------------------------------------------------------
-- Q6. GROUP BY: revenue, profit and orders by Category
-- ----------------------------------------------------------------------------
SELECT Category,
       COUNT(DISTINCT "Order ID") AS orders,
       SUM(Quantity)              AS quantity_sold,
       ROUND(SUM(Sales), 2)       AS total_revenue,
       ROUND(SUM(Profit), 2)      AS total_profit,
       ROUND(AVG(Sales), 2)       AS avg_line_value
FROM orders
GROUP BY Category
ORDER BY total_revenue DESC;


-- ----------------------------------------------------------------------------
-- Q7. GROUP BY: average order value by Segment
-- ----------------------------------------------------------------------------
SELECT Segment,
       COUNT(DISTINCT "Order ID") AS orders,
       ROUND(SUM(Sales), 2)       AS total_revenue,
       ROUND(SUM(Sales) / COUNT(DISTINCT "Order ID"), 2) AS avg_order_value
FROM orders
GROUP BY Segment
ORDER BY avg_order_value DESC;


-- ----------------------------------------------------------------------------
-- Q8. GROUP BY: average order value and revenue by Market
-- ----------------------------------------------------------------------------
SELECT Market,
       COUNT(DISTINCT "Order ID") AS orders,
       ROUND(SUM(Sales), 2)       AS total_revenue,
       ROUND(SUM(Profit), 2)      AS total_profit,
       ROUND(SUM(Sales) / COUNT(DISTINCT "Order ID"), 2) AS avg_order_value
FROM orders
GROUP BY Market
ORDER BY total_revenue DESC;


-- ----------------------------------------------------------------------------
-- Q9. GROUP BY + HAVING: sub-categories with revenue above 500,000
-- ----------------------------------------------------------------------------
SELECT Category, "Sub-Category",
       ROUND(SUM(Sales), 2)  AS total_revenue,
       ROUND(SUM(Profit), 2) AS total_profit
FROM orders
GROUP BY Category, "Sub-Category"
HAVING SUM(Sales) > 500000
ORDER BY total_revenue DESC;


-- ----------------------------------------------------------------------------
-- Q10. ORDER BY: top 10 products by revenue
-- ----------------------------------------------------------------------------
SELECT "Product Name", Category,
       SUM(Quantity)         AS quantity_sold,
       ROUND(SUM(Sales), 2)  AS total_revenue,
       ROUND(SUM(Profit), 2) AS total_profit
FROM orders
GROUP BY "Product Name", Category
ORDER BY total_revenue DESC
LIMIT 10;


-- ----------------------------------------------------------------------------
-- Q11. Top 10 customers by revenue  (assignment question)
-- ----------------------------------------------------------------------------
SELECT "Customer ID", "Customer Name", Segment,
       COUNT(DISTINCT "Order ID") AS orders_placed,
       ROUND(SUM(Sales), 2)       AS total_revenue,
       ROUND(SUM(Profit), 2)      AS total_profit,
       ROUND(SUM(Sales) / COUNT(DISTINCT "Order ID"), 2) AS avg_order_value
FROM orders
GROUP BY "Customer ID", "Customer Name", Segment
ORDER BY total_revenue DESC
LIMIT 10;


-- ----------------------------------------------------------------------------
-- Q12. JOIN: orders with their regional manager (orders JOIN people on Region)
-- ----------------------------------------------------------------------------
SELECT p.Person AS regional_manager,
       o.Region,
       COUNT(DISTINCT o."Order ID") AS orders,
       ROUND(SUM(o.Sales), 2)       AS total_revenue
FROM orders o
JOIN people p ON o.Region = p.Region
GROUP BY p.Person, o.Region
ORDER BY total_revenue DESC
LIMIT 10;


-- ----------------------------------------------------------------------------
-- Q13. JOIN: returned orders - how much revenue came back as returns?
--      (orders LEFT JOIN returns on Order ID)
-- ----------------------------------------------------------------------------
SELECT CASE WHEN r."Order ID" IS NOT NULL THEN 'Returned'
            ELSE 'Not Returned' END        AS order_status,
       COUNT(DISTINCT o."Order ID")        AS orders,
       ROUND(SUM(o.Sales), 2)              AS total_revenue,
       ROUND(SUM(o.Profit), 2)             AS total_profit
FROM orders o
LEFT JOIN returns r ON o."Order ID" = r."Order ID"
GROUP BY order_status;


-- ----------------------------------------------------------------------------
-- Q14. Subquery: customers whose total spending is above the average
--      customer spending
-- ----------------------------------------------------------------------------
SELECT "Customer Name", Segment,
       ROUND(SUM(Sales), 2) AS total_spent
FROM orders
GROUP BY "Customer ID", "Customer Name", Segment
HAVING SUM(Sales) > (
    SELECT AVG(customer_total)
    FROM (SELECT SUM(Sales) AS customer_total
          FROM orders
          GROUP BY "Customer ID")
)
ORDER BY total_spent DESC
LIMIT 10;


-- ----------------------------------------------------------------------------
-- Q15. Subquery: order lines with Sales higher than the average Sales
-- ----------------------------------------------------------------------------
SELECT "Order ID", "Customer Name", Category, Sales
FROM orders
WHERE Sales > (SELECT AVG(Sales) FROM orders)
ORDER BY Sales DESC
LIMIT 10;


-- ----------------------------------------------------------------------------
-- Q16. CASE: classify orders into value bands and count each band
-- ----------------------------------------------------------------------------
SELECT CASE
           WHEN Sales >= 1000 THEN 'High Value (>= 1000)'
           WHEN Sales >= 500  THEN 'Medium Value (500-999)'
           WHEN Sales >= 100  THEN 'Low Value (100-499)'
           ELSE 'Very Low Value (< 100)'
       END                       AS order_value_band,
       COUNT(*)                  AS order_lines,
       ROUND(SUM(Sales), 2)      AS total_revenue,
       ROUND(SUM(Profit), 2)     AS total_profit
FROM orders
GROUP BY order_value_band
ORDER BY total_revenue DESC;


-- ----------------------------------------------------------------------------
-- Q17. CASE: profit status by Category (profitable vs loss-making lines)
-- ----------------------------------------------------------------------------
SELECT Category,
       SUM(CASE WHEN Profit > 0 THEN 1 ELSE 0 END) AS profitable_lines,
       SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END) AS loss_lines,
       COUNT(*)                                    AS total_lines
FROM orders
GROUP BY Category
ORDER BY Category;


-- ----------------------------------------------------------------------------
-- Q18. Yearly trend: revenue and average order value by Year
-- ----------------------------------------------------------------------------
SELECT Year,
       COUNT(DISTINCT "Order ID") AS orders,
       ROUND(SUM(Sales), 2)       AS total_revenue,
       ROUND(SUM(Profit), 2)      AS total_profit,
       ROUND(SUM(Sales) / COUNT(DISTINCT "Order ID"), 2) AS avg_order_value
FROM orders
GROUP BY Year
ORDER BY Year;


-- ----------------------------------------------------------------------------
-- Q19. Top 5 countries by revenue (GROUP BY + ORDER BY + LIMIT)
-- ----------------------------------------------------------------------------
SELECT Country,
       COUNT(DISTINCT "Order ID") AS orders,
       ROUND(SUM(Sales), 2)       AS total_revenue,
       ROUND(AVG(Sales), 2)       AS avg_line_value
FROM orders
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 5;


-- ----------------------------------------------------------------------------
-- Q20. Discount impact: average profit at each discount level (rounded)
-- ----------------------------------------------------------------------------
SELECT ROUND(Discount, 1)      AS discount_level,
       COUNT(*)                AS order_lines,
       ROUND(AVG(Sales), 2)    AS avg_sales,
       ROUND(AVG(Profit), 2)   AS avg_profit
FROM orders
GROUP BY discount_level
ORDER BY discount_level;
