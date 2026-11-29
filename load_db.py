import pandas as pd 
import psycopg
df = pd.read_csv("sample_expenses.csv")
conn = psycopg.connect("dbname=expense_tracker")
cur = conn.cursor()
cur.execute("TRUNCATE expenses RESTART IDENTITY")
for row in df.itertuples(index=False):
    cur.execute("INSERT INTO expenses (expense_date, description, category, amount) VALUES (%s,%s,%s,%s)", row)

conn.commit()
cur.execute("SELECT COUNT(*) FROM expenses")
print(cur.fetchall())
conn.close()
