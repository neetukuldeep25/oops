
-- SQL Module: Question 2

-- 1. Find everyone who works in HR
SELECT *
FROM employees
WHERE department = 'HR';

-- 2. Find employees earning above 45000 in Sales or IT
SELECT *
FROM employees
WHERE salary > 45000
AND department IN ('Sales', 'IT');

-- 3. Find employees whose names contain the letter e
SELECT *
FROM employees
WHERE name LIKE '%e%';

-- 4. Find employees with salary between 36000 and 52000
SELECT *
FROM employees
WHERE salary BETWEEN 36000 AND 52000
ORDER BY salary DESC;

-- 5. Find the 4 lowest salaries
SELECT *
FROM employees
ORDER BY salary ASC
LIMIT 4;

-- 6. Find employees who are not in Pune
SELECT *
FROM employees
WHERE city <> 'Pune'
ORDER BY city ASC, name ASC;
