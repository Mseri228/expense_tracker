import psycopg
def get_spend_per_category():
   conn = psycopg.connect("dbname=expense_tracker") 
   curr = conn.cursor()
   curr.execute("""SELECT category, ROUND(SUM(amount), 2) AS total
    FROM expenses
    GROUP BY category
    ORDER BY total DESC""")
   rows = curr.fetchall()
   conn.close()
   return rows
if __name__ == "__main__":
    for category, total in get_spend_per_category():
        print(f"{category}, {total}")
        