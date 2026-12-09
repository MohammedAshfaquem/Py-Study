# Q1. 🟢 What are aggregate functions?
# Aggregate functions travel through each row and return a single value.
# | Function  | What it does             | Example Use               |
# | --------- | ------------------------ | ------------------------- |
# | `COUNT()` | Counts number of rows    | How many users are there? |
# | `SUM()`   | Adds values together     | Total salary paid?        |
# | `AVG()`   | Calculates average value | Average user age?         |
# | `MIN()`   | Finds the smallest value | Youngest user?            |
# | `MAX()`   | Finds the largest value  | Oldest user?              |


# SELECT COUNT(*), SUM(order_amount), AVG(order_amount),
#        MIN(order_amount), MAX(order_amount)
# FROM orders;


# Q3. 🟡 How do aggregate functions treat NULL?
# All of them ignore NULL, except COUNT(*).

# Q4. 🔴 What do aggregates return when there are no rows?
# COUNT returns 0.
# SUM, AVG, MIN, MAX return NULL.

# Use COALESCE to give a default:
# SELECT COALESCE(SUM(order_amount), 0) FROM orders WHERE status = 'refunded';   -- 0


# Q6. 🔴 Can I use an aggregate function in WHERE?
# No. WHERE runs before grouping, so aggregates don’t exist yet.
# Use HAVING, or a subquery.


# Q7. 🟢 What does GROUP BY do?
# # GROUP BY is used in SQL to group rows that have the same values in one or more columns.

# sql
# SELECT user_id, COUNT(*) AS total_orders, SUM(order_amount) AS total_spent
# FROM orders
# GROUP BY user_id;
# user_id	total_orders	total_spent
# 1	2	400
# 2	2	500
# 3	1	200



# Q12. 🟢 What does HAVING do?

# It filters groups after GROUP BY, and it can use aggregates.
# sql
# SELECT user_id, SUM(order_amount) AS total
# FROM orders
# GROUP BY user_id
# HAVING SUM(order_amount) > 300;
# -- user 1 (400) and user 2 (500)

# Q13. 🟡 WHERE vs HAVING: can I use both together?
# Yes. WHERE filters rows first, then GROUP BY groups, then HAVING filters the groups.

# SELECT user_id, SUM(order_amount) AS total
# FROM orders
# WHERE status = 'paid'            -- 1. filter rows
# GROUP BY user_id                 -- 2. group
# HAVING SUM(order_amount) > 300   -- 3. filter groups
# ORDER BY total DESC;             -- 4. sort
# WHERE	HAVING
# Filters rows	Filters groups
# Before GROUP BY	After GROUP BY
# No aggregates	Aggregates allowed

# Tip: if a condition does not need an aggregate, put it in WHERE. It is faster because fewer rows get grouped.


# Q15. 🔴 Why does AVG of integers show decimals, and how do I round it?
# In PostgreSQL, AVG of an INT column returns NUMERIC (decimals).
# Use ROUND(value, digits) to limit the decimals.