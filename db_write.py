import psycopg
import os

DBNAME = os.environ.get("DB_NAME", "expense_tracker")

def add_expense(expense_date, description, category, amount):
    conn = psycopg.connect(f"dbname={DBNAME}") 
    curr = conn.cursor()
    curr.execute("""INSERT INTO expenses (expense_date, description, category_id, amount) SELECT %s, %s, id, %s FROM categories WHERE name =%s""", (expense_date, description, amount, category))
    inserted = curr.rowcount
    conn.commit()
    conn.close()
    return inserted > 0 

def create_user(username, password_hash):
    conn = psycopg.connect(f"dbname={DBNAME}")
    curr = conn.cursor()
    curr.execute("""INSERT INTO users (username, password_hash)
        VALUES (%s, %s) ON CONFLICT (username) DO NOTHING""",
        (username, password_hash))
    inserted = curr.rowcount
    conn.commit()
    conn.close()
    return inserted > 0