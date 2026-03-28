---RUNNING REVENUE---
SELECT
	DATE_TRUNC('day', o.order_date) AS day,
	SUM(oi.quantity * p.unit_price) AS daily_revenue,
	SUM(SUM(oi.quantity * p.unit_price))
		OVER (ORDER BY DATE_TRUNC('day', o.order_date)) AS cumulative_revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p on oi.product_id = p.product_id
GROUP BY day
ORDER BY day;

---PROFIT ANALYSIS---
SELECT
	p.product_name,
	SUM(oi.quantity * (p.unit_price - p.cost)) AS profit
FROM products p
JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.product_name
ORDER BY profit DESC;

---ORDER STATUS DISTRIBUTION---
SELECT
	order_status,
	COUNT(*) AS orders,
	ROUND(
		COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(),
		2
	) AS percentage
FROM orders
GROUP BY order_status;

---TOP PRODUCTS---
SELECT
	p.product_name,
	SUM(oi.quantity) AS units_sold,
	SUM(oi.quantity * p.unit_price) AS revenue
FROM products p
JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.product_name
ORDER BY revenue DESC;

---CUSTOMER SEGMENTATION---
SELECT
	c.income_level,
	COUNT(DISTINCT c.customer_id) AS customers,
	SUM(oi.quantity * p.unit_price) AS revenue
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
GROUP BY c.income_level
ORDER BY revenue DESC;

---CUSTOMER LIFETIME VALUE---
WITH customer_revenue AS (
	SELECT 
		c.customer_id,
		SUM(oi.quantity * p.unit_price) AS total_revenue
	FROM customers c
	JOIN orders o ON c.customer_id = o.customer_id
	JOIN order_items oi ON o.order_id = oi.order_id
	JOIN products p ON oi.product_id = p.product_id
	GROUP BY c.customer_id
)
SELECT
	AVG(total_revenue) AS avg_clv,
	MAX(total_revenue) AS best_customer,
	MIN(total_revenue) AS lowest_customer
FROM customer_revenue;

---CUSTOMERS WITHOUT ORDERS---
SELECT 
	c.customer_id,
	c.first_name,
	c.last_name
FROM customers c
LEFT JOIN orders o
	ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;




