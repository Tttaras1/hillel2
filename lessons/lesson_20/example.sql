import sqlite3

CREATE TABLE studens (
    id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    age INTEGER
)

CREATE TABLE courses (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL
)

CREATE TABLE enrollments (
    id INTEGER PRIMARY KEY,
    student_id INTEGER,
    course_id INTEGER,
    FOREIGN KEY (student_id) REFERENCES students(id)
    FOREIGN KEY (course_id) REFERENCES courses(id)
)

CREATE TABLE employees (
    id INTEGER PRIMARRY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    age INTEGER CHECK(age >= 18),
    status TEXT DEFAULT "active"
)