-- E-commerce Sales Report
-- This query generates a comprehensive sales report by joining multiple tables

SELECT 
    c.customer_id,
    c.name AS customer_name,
    c.email,
    p.product_id,
    p.product_name,
    p.category,
    o.order_id,
    o.order_date,
    oi.quantity,
    p.price AS unit_price,
    ROUND(oi.quantity * p.price, 2) AS total_amount,
    py.payment_method,
    py.payment_date
FROM 
    orders o
JOIN 
    customers c ON o.customer_id = c.customer_id
JOIN 
    order_items oi ON o.order_id = oi.order_id
JOIN 
    products p ON oi.product_id = p.product_id
LEFT JOIN 
    payments py ON o.order_id = py.order_id
ORDER BY 
    o.order_date DESC, c.name;

-- Additional useful queries for analysis

-- 1. Total Sales by Category
SELECT 
    p.category,
    COUNT(DISTINCT oi.order_id) AS order_count,
    SUM(oi.quantity) AS total_quantity,
    ROUND(SUM(oi.quantity * p.price), 2) AS total_revenue
FROM 
    order_items oi
JOIN 
    products p ON oi.product_id = p.product_id
GROUP BY 
    p.category
ORDER BY 
    total_revenue DESC;

-- 2. Top Customers by Spending
SELECT 
    c.customer_id,
    c.name AS customer_name,
    c.email,
    COUNT(DISTINCT o.order_id) AS order_count,
    ROUND(SUM(oi.quantity * p.price), 2) AS total_spent
FROM 
    customers c
JOIN 
    orders o ON c.customer_id = o.customer_id
JOIN 
    order_items oi ON o.order_id = oi.order_id
JOIN 
    products p ON oi.product_id = p.product_id
GROUP BY 
    c.customer_id, c.name, c.email
ORDER BY 
    total_spent DESC
LIMIT 10;

-- 3. Monthly Sales Trend
SELECT 
    strftime('%Y-%m', o.order_date) AS month,
    COUNT(DISTINCT o.order_id) AS order_count,
    ROUND(SUM(oi.quantity * p.price), 2) AS total_revenue
FROM 
    orders o
JOIN 
    order_items oi ON o.order_id = oi.order_id
JOIN 
    products p ON oi.product_id = p.product_id
GROUP BY 
    strftime('%Y-%m', o.order_date)
ORDER BY 
    month;
