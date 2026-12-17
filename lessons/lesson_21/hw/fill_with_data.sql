INSERT INTO authors (first_name, last_name, birth_date)
VALUES
    ('Taras', 'Shevchenko', '1814-03-09'),
    ('Lesya', 'Ukrainka', '1871-02-25'),
    ('Ivan', 'Franko', '1856-08-27'),
    ('Mykhailo', 'Kotsiubynsky', '1864-09-17'),
    ('Olha', 'Kobylianska', '1863-11-27');


INSERT INTO books (author_id, title, isbn, publication_year, price)
VALUES
    (1, 'Kobzar', NULL, 1840, 15.99),
    (1, 'Haidamaky', NULL, 1841, 12.50),
    (1, 'Hamaliia', NULL, 1844,  9.99),

    (2, 'Cassandra', NULL, 1907, 10.99),
    (2, 'The Forest Song', NULL, 1911, 13.50),
    (2, 'The Stone Host', NULL, 1912, 11.25),

    (3, 'Boa Constrictor', NULL, 1878,  9.50),
    (3, 'Boryslav Is Laughing', NULL, 1881, 12.99),
    (3, 'Zakhar Berkut', NULL, 1883,  8.99),

    (4, 'The Duel and Other Stories', NULL, 1903, 11.75),
    (4, 'Into the Sinful World', NULL, 1905,  9.25),
    (4, 'Intermezzo', NULL, 1908, 14.99),

    (5, 'The Person', NULL, 1891, 10.50),
    (5, 'The Princess', NULL, 1895, 12.00),
    (5, 'Earth', NULL, 1902, 13.99);


INSERT INTO reader (first_name, last_name)
VALUES
    ('Olena', 'Kovalenko'),
    ('Andrii', 'Melnyk'),
    ('Iryna', 'Shevchenko'),
    ('Maksym', 'Bondarenko'),
    ('Sofia', 'Tkachenko'),
    ('Dmytro', 'Kovalchuk'),
    ('Kateryna', 'Boyko'),
    ('Bohdan', 'Moroz'),
    ('Nadiia', 'Lysenko'),
    ('Roman', 'Marchenko');

INSERT INTO borrowings(book_id, reader_id, borrowed_at)
SELECT books.id, readers.id, CURRENT_TIMESTAMP
FROM books
JOIN readers
ON readers.first_name = 'Olena'
AND readers.last_name = 'Kovalenko'
WHERE books.title = 'Kobzar'

INSERT INTO borrowings (book_id, reader_id, borrowed_at, returned_at)
VALUES
    (3,  2, DATE '2026-11-01', NULL),
    (4,  3, DATE '2026-11-02', NULL),
    (5,  4, DATE '2026-11-03', NULL),
    (6,  5, DATE '2026-11-04', NULL),
    (7,  6, DATE '2026-11-05', NULL),
    (8,  7, DATE '2026-11-06', NULL),
    (9,  8, DATE '2026-11-07', NULL),
    (10, 9, DATE '2026-11-08', NULL),
    (10, 10, DATE '2026-11-09', NULL);
    (5, 10, DATE '2026-11-09', NULL);