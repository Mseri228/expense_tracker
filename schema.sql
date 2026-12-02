CREATE TABLE categories (
    id SERIAL PRIMARY KEY,
    name VARCHAR(30) UNIQUE
);

CREATE TABLE expenses (
id SERIAL PRIMARY KEY,
expense_date DATE,
description VARCHAR(100),
category_id INTEGER REFERENCES categories(id),
amount NUMERIC(8,2)
);

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
);