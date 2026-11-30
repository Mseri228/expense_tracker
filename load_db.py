import pandas as pd 
import psycopg
df = pd.read_csv("sample_expenses.csv")
conn = psycopg.connect("dbname=expense_tracker")
cur = conn.cursor()
cur.execute("TRUNCATE expenses, categories RESTART IDENTITY")
for name in df["category"].unique():
    cur.execute("INSERT INTO categories (name) VALUES (%s)", (name,))
for row in df.itertuples(index=False):
    cur.execute("INSERT INTO expenses (expense_date, description, category_id, amount) SELECT %s, %s, id, %s FROM categories WHERE name = %s", (row.expense_date, row.description, row.amount, row.category))

conn.commit()
cur.execute("SELECT COUNT(*) FROM expenses")
print(cur.fetchall())
conn.close()
