CREATE TABLE customers (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    city VARCHAR(50)
);

CREATE TABLE orders (
    id INT PRIMARY KEY,
    item VARCHAR(100),
    amount INT,
    customer_id INT
);

INSERT INTO customers (id, name, city)
VALUES
(1, 'Anita', 'Pune'),
(2, 'Bilal', 'Mumbai'),
(3, 'Chitra', 'Pune'),
(4, 'Deepak', 'Delhi');

INSERT INTO orders (id, item, amount, customer_id)
VALUES
(1, 'Laptop', 50000, 1),
(2, 'Mouse', 500, 1),
(3, 'Keyboard', 1000, 2),
(4, 'Mobile', 15000, NULL);


-- Report 1: Pune customers' orders

SELECT customers.name, orders.item
FROM customers
INNER JOIN orders
ON customers.id = orders.customer_id
WHERE customers.city = 'Pune'
ORDER BY customers.name, orders.item;


-- Report 2: Customers who never ordered

SELECT customers.name, customers.city
FROM customers
LEFT JOIN orders
ON customers.id = orders.customer_id
WHERE orders.customer_id IS NULL
ORDER BY customers.name;


-- Report 3: Orders without a customer

SELECT orders.id, orders.item, orders.amount
FROM customers
RIGHT JOIN orders
ON customers.id = orders.customer_id
WHERE customers.id IS NULL
ORDER BY orders.amount;


-- Report 4: Every customer with their orders

SELECT customers.name, orders.item, orders.amount
FROM customers
LEFT JOIN orders
ON customers.id = orders.customer_id
ORDER BY customers.name;