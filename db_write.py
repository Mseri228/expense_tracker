import psycopg
def add_expense(expense_date, description, category, amount):
    conn = psycopg.connect("dbname=expense_tracker") 
    curr = conn.cursor()
    curr.execute("INSERT INTO expenses (expense_date, description, category, amount) VALUES (%s,%s,%s,%s)", (expense_date, description, category, amount))
    conn.commit()
    conn.close()
    