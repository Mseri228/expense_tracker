from fastapi.testclient import TestClient
from api import app

client = TestClient(app)

def test_spend_per_category_returns_list():
    response = client.get("/spend_per_category")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_expense_without_token_is_401():
    body = {"expense_date": "2026-12-02", "description": "test",
            "category": "Eating out", "amount": 1}
    response = client.post("/expenses", json=body)
    assert response.status_code == 401

def test_login_wrong_password_is_401():
    response = client.post("/login", json={"username": "PISKA", "password": "wrongpass"})
    assert response.status_code == 401
def test_login_unknown_user_is_401():
    response = client.post("/login", json={"username": "NOBODY", "password": "PISKA123"})
    assert response.status_code == 401

