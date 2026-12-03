import os

os.environ["DB_NAME"] = "expense_test"
os.environ.setdefault("SECRET_KEY", "test-secret")

import psycopg
import pytest


@pytest.fixture
def clean_db():
    conn = psycopg.connect("dbname=expense_test")
    conn.execute("TRUNCATE expenses, users, categories RESTART IDENTITY")
    conn.execute("INSERT INTO categories (name) VALUES ('Eating out')")
    conn.commit()
    conn.close()
    yield