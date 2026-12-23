# Expense Tracker API with Analytics

A small backend project: a FastAPI service that stores expenses in PostgreSQL, plus a separate analytics script that reads the data with Pandas and NumPy and create charts with Matplotlib.

## Setup

1. Create a virtual environment: `python -m venv .venv`
2. Activate it (PowerShell): `.venv\Scripts\Activate.ps1`
   - If PowerShell blocks the script, run `Set-ExecutionPolicy -Scope Process RemoteSigned` first, or use Command Prompt.
3. Install the libraries: `pip install -r requirements.txt`
4. Open pgAdmin 4 and create a new, empty database.
5. In that database, run `schema.sql` to create the tables (`users`, `categories`, `expenses`).
6. Then run `seed.sql` to insert the dummy data.
7. Create a `.env` file in the project folder (next to `main.py`) with these variables:
   ```
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=your_database_name
   DB_USER=postgres
   DB_PASSWORD=your_password
   ```
8. In the same `.env` file, add the connection URL used by `analytics.py`:
   ```
   DB_URL=postgresql+psycopg2://USER:PASSWORD@HOST:PORT/DBNAME
   ```
   Replace the placeholders with your real values. The variable name must be exactly `DB_URL`.

## Run the API (main.py)

9. Start the server: `uvicorn main:app --reload`
10. Open `http://127.0.0.1:8000/docs` in your browser.
11. Try the endpoints from that page:

| Method | Route | What it does |
| --- | --- | --- |
| POST | `/expenses` | Add an expense (`user_id`, `category_id`, `amount`, `buy_date`, `item_name`) |
| GET | `/expenses` | List all expenses |
| GET | `/expenses/{user_id}` | List one user's expenses |
| PUT | `/expenses/{exp_id}` | Update an expense by its id |
| DELETE | `/expenses/{exp_id}` | Delete an expense by its id |
| GET | `/expenses/summary/{user_id}` | Monthly totals for one user |

## Run the analytics (analytics.py)

12. Run `python analytics.py`. It prints the category totals, monthly totals, top 5 expenses, and the average and standard deviation of spending.

## Notes

- `user_id` and `category_id` must already exist in the `users` and `categories` tables, otherwise the API returns a 400.
- Never commit your `.env` file. It is listed in `.gitignore`.