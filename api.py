from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from datetime import date
from db_write import add_expense
from fastapi import FastAPI, HTTPException

from db_report import get_spend_per_category

app = FastAPI()

@app.get("/spend_per_category")
def spend_per_category():
    rows = get_spend_per_category()
    return [{"category": c, "total": float(t)} for c, t in rows]
@app.get("/")
def dashboard():
    return FileResponse("dashboard.html")

class ExpenseIn(BaseModel):
    expense_date: date
    description: str
    category: str
    amount: float

@app.post("/expenses")
def create_expense(expense: ExpenseIn):
    ok = add_expense(expense.expense_date, expense.description,
                     expense.category, expense.amount)
    if not ok:
        raise HTTPException(status_code=400, detail="Unknown category")
    return {"status": "created"}    