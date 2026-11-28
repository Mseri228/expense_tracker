
CREATE TABLE expenses (
id SERIAL PRIMARY KEY,
expense_date DATE,
description VARCHAR(100),
category VARCHAR(30),
amount NUMERIC(8,2)
);