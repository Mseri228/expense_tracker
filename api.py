from fastapi.responses import FileResponse
from auth import get_current_user
from pydantic import BaseModel
from datetime import date
from fastapi import FastAPI, HTTPException
from db_write import add_expense, create_user
from db_report import get_spend_per_category, get_password_hash
from auth import hash_password, verify_password, create_token, get_current_user
from fastapi import FastAPI, HTTPException, Depends 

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
def create_expense(expense: ExpenseIn, username: str = Depends(get_current_user)):
    ok = add_expense(expense.expense_date, expense.description,
                     expense.category, expense.amount)
    if not ok:
        raise HTTPException(status_code=400, detail="Unknown category")
    return {"status": "created"}
   
class UserIn(BaseModel):
    username: str
    password: str

@app.post("/register")
def register(user: UserIn):
    ok = create_user(user.username, hash_password(user.password))
    if not ok:
        raise HTTPException(status_code=400, detail="Username taken")
    return {"status": "registered"}

@app.post("/login")
def login(user: UserIn):
    stored = get_password_hash(user.username)
    if stored is None or not verify_password(user.password, stored):
        raise HTTPException(status_code=401, detail="Wrong username or password")
    return {"access_token": create_token(user.username), "token_type": "bearer"}