
-- Session 21: Problem 10
-- A Library With Linked Tables

-- Step 1: Create Database
CREATE DATABASE library_db;

USE library_db;

-- Step 2: Create Books Table
CREATE TABLE books (
    id INT PRIMARY KEY,
    title VARCHAR(100),
    author VARCHAR(100)
);

-- Step 3: Create Members Table
CREATE TABLE members (
    id INT PRIMARY KEY,
    name VARCHAR(100)
);

-- Step 4: Create Loans Table
CREATE TABLE loans (
    member_id INT,
    book_id INT,
    FOREIGN KEY (member_id) REFERENCES members(id),
    FOREIGN KEY (book_id) REFERENCES books(id)
);

-- Step 5: Insert 4 Books
INSERT INTO books (id, title, author)
VALUES
(1, 'Python Basics', 'John'),
(2, 'Learn SQL', 'David'),
(3, 'JavaScript Guide', 'Alex'),
(4, 'HTML and CSS', 'Smith');

-- Step 6: Insert 3 Members
INSERT INTO members (id, name)
VALUES
(1, 'Asha'),
(2, 'Rohit'),
(3, 'Priya');

-- Step 7: Insert 3 Loans
INSERT INTO loans (member_id, book_id)
VALUES
(1, 2),
(2, 1),
(1, 3);

-- Step 8: Display All Books
SELECT * FROM books;

-- Step 9: Display All Members
SELECT * FROM members;

-- Step 10: Display All Loans
SELECT * FROM loans;
