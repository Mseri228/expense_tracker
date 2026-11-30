import psycopg
def get_spend_per_category():
   conn = psycopg.connect("dbname=expense_tracker") 
   curr = conn.cursor()
   curr.execute("""SELECT categories.name, ROUND(SUM(expenses.amount), 2) AS total
    FROM expenses
    JOIN categories on expenses.category_id = categories.id
    GROUP BY categories.name
    ORDER BY total DESC""")
   rows = curr.fetchall()
   conn.close()
   return rows
if __name__ == "__main__":
    for category, total in get_spend_per_category():
        print(f"{category}, {total}")
        