SELECT ROUND(SUM(amount), 2) AS total FROM expenses;

SELECT category, ROUND(SUM(amount), 2) AS total
FROM expenses
GROUP BY category
ORDER BY total DESC;

SELECT ROUND(AVG(amount), 2) AS average from expenses;

SELECT expense_date, description, category, amount
FROM expenses
ORDER BY amount DESC
LIMIT 5; 

SELECT date_trunc('month', expense_date)::date AS month, ROUND(SUM(amount), 2) AS total
FROM expenses
GROUP BY month
ORDER BY month DESC

