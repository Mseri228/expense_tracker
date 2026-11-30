import psycopg
def add_expense(expense_date, description, category, amount):
    conn = psycopg.connect("dbname=expense_tracker") 
    curr = conn.cursor()
    curr.execute("""INSERT INTO expenses (expense_date, description, category_id, amount) SELECT %s, %s, id, %s FROM categories WHERE name =%s""", (expense_date, description, amount, category))
    inserted = curr.rowcount
    conn.commit()
    conn.close()
    return inserted > 0 
    