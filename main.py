from fastapi import FastAPI,HTTPException
import psycopg2, psycopg2.errors
from schemas import Expense
import os
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()

@app.get("/expenses")
def get_expenses():
    with psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            dbname =os.getenv("DB_NAME"),
            user = os.getenv("DB_USER"),
            password = os.getenv("DB_PASSWORD")
        ) as conn:

            with conn.cursor() as cur:
                  cur.execute("SELECT * FROM expenses")
                  rows = cur.fetchall()
            return {"expenses":rows}
    
@app.get("/expenses/{user_id}")
def get_id_expenses(user_id:int):
    with psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            dbname =os.getenv("DB_NAME"),
            user = os.getenv("DB_USER"),
            password = os.getenv("DB_PASSWORD")
        ) as conn:

            with conn.cursor() as cur:
                  cur.execute("SELECT * FROM expenses " \
                  "where user_id = %s",(user_id,))
                  rows = cur.fetchall()
                  if not rows:
                    raise HTTPException(status_code=404, detail="Expense not found")
            return {"expenses":rows}


@app.post("/expenses")
def post_expense(expense:Expense):
    with psycopg2.connect(
                host=os.getenv("DB_HOST"),
                port=os.getenv("DB_PORT"),
                dbname =os.getenv("DB_NAME"),
                user = os.getenv("DB_USER"),
                password = os.getenv("DB_PASSWORD")
            ) as conn:
    
            with conn.cursor() as cur:
                try:   
                    cur.execute("""INSERT INTO expenses (user_id,category_id,amount,buy_date,item_name) VALUES (%s,%s,%s,%s,%s)
                    RETURNING *""",
                    (expense.user_id,expense.category_id,expense.amount,expense.buy_date,expense.item_name),)
                    new_expense =  cur.fetchone()
                except psycopg2.errors.ForeignKeyViolation:
                    raise HTTPException(status_code=400, detail="User or category does not exist")
                return {"expenses":new_expense}

@app.put("/expenses/{exp_id}")
def expense_put(exp_id:int,expense:Expense):
    with psycopg2.connect(
                    host=os.getenv("DB_HOST"),
                    port=os.getenv("DB_PORT"),
                    dbname =os.getenv("DB_NAME"),
                    user = os.getenv("DB_USER"),
                    password = os.getenv("DB_PASSWORD")
                ) as conn:
        
                with conn.cursor() as cur:
                    try:
                        cur.execute("""UPDATE expenses SET user_id=%s,category_id=%s,amount=%s,buy_date=%s,item_name=%s
                        where id =%s
                        RETURNING *""",
                        (expense.user_id,expense.category_id,expense.amount,expense.buy_date,expense.item_name,exp_id),)
                        upd_expense =  cur.fetchone()
                        if  upd_expense is None:
                            raise HTTPException(status_code=404, detail="Expense not found")
                    except psycopg2.errors.ForeignKeyViolation:
                        raise HTTPException(status_code=400, detail="User or category does not exist")
                    return {"expenses":upd_expense}

    
@app.delete("/expenses/{exp_id}")
def expense_delete(exp_id:int):
    with psycopg2.connect(
                    host=os.getenv("DB_HOST"),
                    port=os.getenv("DB_PORT"),
                    dbname =os.getenv("DB_NAME"),
                    user = os.getenv("DB_USER"),
                    password = os.getenv("DB_PASSWORD")
                ) as conn:
        
                    with conn.cursor() as cur:
                        cur.execute("""delete from expenses where id =%s
                        RETURNING *""",
                        (exp_id,),)
    
                        del_expense =  cur.fetchone()
                        if del_expense is None:
                               raise HTTPException(status_code=404, detail="Expense not found")
                    return {"message":"Expense deleted","id":del_expense[0]}

@app.get("/expenses/summary/{user_id}")
def expense_summary(user_id:int):
    with psycopg2.connect(
                    host=os.getenv("DB_HOST"),
                    port=os.getenv("DB_PORT"),
                    dbname =os.getenv("DB_NAME"),
                    user = os.getenv("DB_USER"),
                    password = os.getenv("DB_PASSWORD")
                ) as conn:
        
                    with conn.cursor() as cur:
                        cur.execute("""select user_id, DATE_TRUNC('month',buy_date) as month, sum(amount) as total_expense from expenses where user_id = %s group by user_id,month order by month""",(user_id,),)
    
                        expense_summary =  cur.fetchall()
                        if not expense_summary:
                               raise HTTPException(status_code=404, detail="No expense summary found for the user")
                    return {"message":"User expense summary","expenses":expense_summary}
@app.get("/expenses/all_summary/")
def expense_all_summary():
    with psycopg2.connect(
                    host=os.getenv("DB_HOST"),
                    port=os.getenv("DB_PORT"),
                    dbname =os.getenv("DB_NAME"),
                    user = os.getenv("DB_USER"),
                    password = os.getenv("DB_PASSWORD")
                ) as conn:
        
                    with conn.cursor() as cur:
                        cur.execute("""select user_id, DATE_TRUNC('month',buy_date) as month, sum(amount) as total_expense from expenses group by user_id,month order by user_id""",)
    
                        expense_all_summary =  cur.fetchall()
                        if not expense_all_summary:
                               raise HTTPException(status_code=404, detail="No expense summary found")
                    return {"message":"All expense summary","expenses":expense_all_summary}


