-- get all summary
select user_id, DATE_TRUNC('month',buy_date) as month, sum(amount) as total_expense from expenses group by user_id,month order by user_id

-- get summary 
select user_id, DATE_TRUNC('month',buy_date) as month, sum(amount) as total_expense 
from expenses
where user_id = %s
group by user_id,month
order by month;

-- get by id 
SELECT * FROM expenses where user_id = %s

-- post 
INSERT INTO expenses (user_id,category_id,amount,buy_date,item_name) VALUES (%s,%s,%s,%s,%s) RETURNING *

-- put
UPDATE expenses SET user_id=%s,category_id=%s,amount=%s,buy_date=%s,item_name=%s where id =%s RETURNING *

-- delete
DELETE FROM expenses where id = %s RETURNING *


---------- ANALYTICS QUERIES -----------------
-- get total expense by category for a user
select ct.category, sum(ep.amount) as total_expense
from expenses as ep
join categories as ct
on ct.id = ep.category_id
group by ct.category
order by total_expense desc;