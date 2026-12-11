


-- due: november 6 2026

-- Create Items Table
CREATE TABLE items (
    id INT PRIMARY KEY,
    item VARCHAR(100),
    category VARCHAR(50),
    price INT,
    stock INT
);


-- Q1. Insert two items
INSERT INTO items (id, item, category, price, stock)
VALUES
(15, 'Paratha', 'Meal', 40, 25),
(16, 'Thali', 'Meal', 90, 4);

-- Q2. Increase Snack price by 1
UPDATE items
SET price = price + 1
WHERE category = 'Snack';

-- Q3. Record sales
UPDATE items
SET stock = stock - 5
WHERE id = 15;

UPDATE items
SET stock = stock - 4
WHERE id = 16;

-- Q4. Check items with zero stock first
SELECT *
FROM items
WHERE stock = 0;

-- Delete items with zero stock
DELETE FROM items
WHERE stock = 0;

-- Q5. Show all items sorted by category and item
SELECT item, category, price, stock
FROM items
ORDER BY category, item;
