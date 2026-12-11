-- Query 1: Total sales by city

SELECT customers.city, SUM(orders.amount) AS total
FROM customers
INNER JOIN orders
ON customers.id = orders.customer_id
GROUP BY customers.city
ORDER BY total DESC;