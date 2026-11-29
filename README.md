# Expense Tracker

A small data pipeline built to practise the full backend flow:
CSV → PostgreSQL → FastAPI → Chart.js dashboard → LLM summary.

All data in `sample_expenses.csv` is dummy data.

## Stack
Python, pandas, PostgreSQL, psycopg 3, FastAPI, Chart.js, Anthropic API

## Files
- `schema.sql` creates the `expenses` table
- `load_db.py` loads the CSV into PostgreSQL
- `queries.sql` holds the SQL queries (total, per category, average, top 5, per month)
- `db_report.py` gets spend per category from the database
- `api.py` is the FastAPI app: `/spend_per_category` returns JSON and `/` serves the dashboard
- `dashboard.html` is a Chart.js bar chart that fetches the API
- `summary.py` sends the category totals to Claude and prints a short written summary

## Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install pandas "psycopg[binary]" "fastapi[standard]" anthropic

createdb expense_tracker
psql -d expense_tracker -f schema.sql
python load_db.py
```

## Run
```bash
fastapi dev api.py                      # dashboard at http://127.0.0.1:8000/
export ANTHROPIC_API_KEY="your-key"
python summary.py                       # LLM summary
```

## What I learned
- SQL aggregation (`GROUP BY`, `date_trunc`) and `NUMERIC` for money
- Connecting Python to PostgreSQL with parameterised queries
- Serving JSON from FastAPI and consuming it with `fetch` in the browser
- Calling an LLM API from Python and handling the response blocks