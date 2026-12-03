import psycopg
import os 

DBNAME = os.environ.get("DB_NAME", "expense_tracker")
def get_spend_per_category():
   conn = psycopg.connect(f"dbname={DBNAME}")
   curr = conn.cursor()
   curr.execute("""SELECT categories.name, ROUND(SUM(expenses.amount), 2) AS total
    FROM expenses
    JOIN categories on expenses.category_id = categories.id
    GROUP BY categories.name
    ORDER BY total DESC""")
   rows = curr.fetchall()
   conn.close()
   return rows

def get_password_hash(username):
    conn = psycopg.connect(f"dbname={DBNAME}")
    curr = conn.cursor()
    curr.execute("SELECT password_hash FROM users WHERE username = %s",
                 (username,))
    row = curr.fetchone()
    conn.close()
    return row[0] if row else None
if __name__ == "__main__":
    for category, total in get_spend_per_category():
        print(f"{category}, {total}")
        