# Expense Tracker

![Tests](https://github.com/Mseri228/expense_tracker/actions/workflows/tests.yml/badge.svg)
**Live demo:** https://expense-tracker-pjfj.onrender.com
(Free Render plan: the first request after ~15 min idle takes ~50 s to wake up. API docs at `/docs`.)

Expense data in PostgreSQL, served by a FastAPI backend, shown on a Chart.js dashboard, with an LLM-written spending summary.

## Stack

Python, PostgreSQL (psycopg 3), pandas, FastAPI, Chart.js, Anthropic API

## Database

Three tables, with a foreign key between expenses and categories:

- `categories` (id, name): one row per category, name is unique
- `expenses` (id, expense_date, description, category_id, amount): `category_id` references `categories(id)`
- `users` (id, username unique, password_hash): login accounts

`schema.sql` builds all three tables from scratch.

## Setup

```
python -m venv venv
source venv/bin/activate
pip install "fastapi[standard]" psycopg pandas anthropic "pwdlib[argon2]" pyjwt

createdb expense_tracker
psql -d expense_tracker -f schema.sql
python load_db.py
```

`load_db.py` reads `sample_expenses.csv`, fills `categories`, then fills `expenses`. It wipes both tables first, so running it again resets the data.

## Run

```
export SECRET_KEY=$(openssl rand -hex 32)
fastapi dev api.py
```
`SECRET_KEY` signs login tokens. Set it in the same terminal before starting the server.


- `http://127.0.0.1:8000/` is the dashboard
- `http://127.0.0.1:8000/docs` is the interactive API docs

## Tests

Tests run against a separate database, so your real data is never touched.

```
pip install pytest httpx
createdb expense_test
psql expense_test -f schema.sql
pytest -v
```

`conftest.py` points the app at `expense_test` and empties its tables before each test.

## Run with Docker

Starts the API and a PostgreSQL database together. No local Python or Postgres needed.

```
export SECRET_KEY=$(openssl rand -hex 32)
docker compose up --build
```

The API is then at `http://127.0.0.1:8000/docs`. Stop it with Ctrl+C. `docker compose down` removes the containers, and `docker compose down -v` also deletes the database.

## API

| Method | Path | What it does |
|--------|------|--------------|
| GET | `/spend_per_category` | Total spend per category, largest first |
| POST | `/register` | Create a user (hashed password) |
| POST | `/login` | Returns an access token (valid 1 hour) |
| POST | `/expenses` | Add an expense (needs `Authorization: Bearer <token>`) |

/expenses returns 401 without a valid token

POST body:

```json
{
  "expense_date": "2026-10-30",
  "description": "pizza",
  "category": "Eating out",
  "amount": 15
}
```

Returns `{"status": "created"}`. Returns 400 if the category does not exist and 422 if the body is invalid.

## Files

- `api.py`: FastAPI routes
- `db_report.py`: read queries (spend per category, password lookup)
- `db_write.py`: write queries (add an expense, create a user)
- `load_db.py`: loads the CSV into the database
- `queries.sql`: example SQL queries
- `summary.py`: asks an LLM to summarise spending
- `auth.py`: password hashing and token creation/checking
- `conftest.py`: test setup (test database and the `clean_db` fixture)
- `test_api.py`: pytest tests for the API
- `requirements.txt`: Python libraries (used by the Dockerfile)
- `Dockerfile`: builds the API image
- `docker-compose.yml`: runs the API and PostgreSQL together

## LLM summary

```
export ANTHROPIC_API_KEY=your-key
python summary.py
```