from pydantic import BaseModel
from datetime import date

class Expense(BaseModel):
    user_id: int
    category_id: int 
    amount: float
    buy_date: date
    item_name: str