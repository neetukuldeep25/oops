
-- Step 1: Update books table

-- Book title must be required
ALTER TABLE books
ALTER COLUMN title SET NOT NULL;

-- Add copies column with default value 1
ALTER TABLE books
ADD COLUMN copies INT NOT NULL DEFAULT 1;

-- Copies can never be negative
ALTER TABLE books
ADD CONSTRAINT check_copies CHECK (copies >= 0);


-- Step 2: Update members table

-- Member name must be required
ALTER TABLE members
ALTER COLUMN name SET NOT NULL;

-- Add unique email column
ALTER TABLE members
ADD COLUMN email VARCHAR(100) UNIQUE;


-- Step 3: Update loans table

-- Both foreign key columns are required
ALTER TABLE loans
ALTER COLUMN member_id SET NOT NULL;

ALTER TABLE loans
ALTER COLUMN book_id SET NOT NULL;

-- Step 4: Insert books

INSERT INTO books (id, title, author)
VALUES
(5, 'Wings of Fire', 'A.P.J. Abdul Kalam'),
(6, 'Godan', 'Munshi Premchand'),
(7, 'Malgudi Days', 'R.K. Narayan');


-- Step 5: Insert members

INSERT INTO members (id, name, email)
VALUES
(4, 'Anita', 'anita@gmail.com'),
(5, 'Bilal', 'bilal@gmail.com'),
(6, 'Chitra', 'chitra@gmail.com');


-- Step 6: Insert loans

INSERT INTO loans (member_id, book_id)
VALUES
-- Anita has books 1 and 2
(4, 1),
(4, 2),

-- Bilal has books 1, 3 and 2
(5, 1),
(5, 3),
(5, 2);

-- Report 1: Every member with number of books on loan

SELECT members.name, COUNT(loans.book_id) AS num_books
FROM members
LEFT JOIN loans
ON members.id = loans.member_id
GROUP BY members.id, members.name
ORDER BY members.name;