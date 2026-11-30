INSERT INTO categories (name)
SELECT DISTINCT category FROM expenses;

ALTER TABLE expenses
ADD COLUMN category_id INTEGER REFERENCES categories(id);

UPDATE expenses
SET category_id = categories.id
FROM categories
WHERE expenses.category = categories.name;psql -d expense_tracker -f migrate2.sql
