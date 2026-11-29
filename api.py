from fastapi import FastAPI
from fastapi.responses import FileResponse

from db_report import get_spend_per_category

app = FastAPI()

@app.get("/spend_per_category")
def spend_per_category():
    rows = get_spend_per_category()
    return [{"category": c, "total": float(t)} for c, t in rows]
@app.get("/")
def dashboard():
    return FileResponse("dashboard.html")
