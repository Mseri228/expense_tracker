SELECT ROUND(SUM(amount), 2) AS total FROM expenses;

SELECT categories.name, ROUND(SUM(expenses.amount), 2) AS total
    FROM expenses
    JOIN categories on expenses.category_id = categories.id
    GROUP BY categories.name
    ORDER BY total DESC;

SELECT ROUND(AVG(amount), 2) AS average from expenses;

SELECT expense_date, description, categories.name, amount
FROM expenses
JOIN categories on expenses.category_id = categories.id
ORDER BY amount DESC
LIMIT 5; 

SELECT date_trunc('month', expense_date)::date AS month, ROUND(SUM(amount), 2) AS total
FROM expenses
GROUP BY month
ORDER BY month DESC;

SELECT expenses.description, categories.name, expenses.amount
FROM expenses
JOIN categories on expenses.category_id = categories.id
ORDER BY expenses.id DESC
LIMIT 5;

