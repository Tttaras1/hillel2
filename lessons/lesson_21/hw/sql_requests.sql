-- Вивести всі книги.
SELECT * FROM books
-- Вивести авторів та їхні книги.
SELECT books.title, authors.first_name, authors.last_name
FROM books
join authors
ON authors.id = books.author_id;

-- Знайти книги конкретного автора.
SELECT books.title FROM books
JOIN authors
    ON authors.id = books.author_id
WHERE authors.first_name = 'Lesya'

-- Знайти книги, видані після 2020 року.
-- ( Sorry my fill data max year is 1912)
SELECT * FROM books
WHERE books.publication_year > 1910
-- Вивести читачів, які брали книги.
SELECT readers.* FROM readers
JOIN borrowings
 ON readers.id = borrowings.reader_id
-- Знайти книги, які зараз знаходяться у читачів.
SELECT books.* from books
JOIN borrowings
 ON borrowings.book_id = books.id
WHERE borrowings.returned_at is NULL
-- Вивести кількість книг кожного автора.
SELECT
	authors.id,
	authors.first_name,
	authors.last_name,
	COUNT(books.id) as book_count
FROM authors
LEFT JOIN books
	ON books.author_id = authors.id
GROUP BY authors.id
-- Знайти читача, який брав найбільше книг.
SELECT
	readers.id,
	readers.first_name,
	readers.last_name,
	COUNT(borrowings.id) AS borrowing_count
FROM readers
JOIN borrowings
  ON readers.id = borrowings.reader_id
GROUP BY readers.id, readers.first_name, readers.last_name
ORDER BY borrowing_count DESC
LIMIT 1;
-- Вивести книги, які ще жодного разу не видавалися.
SELECT
	books.id,
	books.title,
	COUNT(borrowings.id) AS borrowing_count
FROM books
LEFT JOIN borrowings
  ON books.id = borrowings.book_id
GROUP BY books.id, books.title
HAVING COUNT(borrowings.id) = 0
-- Вивести список прострочених книг, використовуючи умовний термін повернення 14 днів.
SELECT *
FROM borrowings
WHERE borrowings.returned_at IS NULL
	AND borrowings.borrowed_at + 14 < CURRENT_DATE