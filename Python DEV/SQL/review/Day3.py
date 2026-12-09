# Q1. 🟢 What is a clause in SQL?
# A clause is a part of a query that does one specific job.
# A full query is built by joining clauses together.

# Q2. 🟢 Which are the main SQL clauses?
# Clause	Job	Example
# SELECT	choose the columns	SELECT name
# FROM	choose the table	FROM users
# WHERE	filter rows	WHERE age > 18
# GROUP BY	group rows	GROUP BY city
# HAVING	filter groups	HAVING COUNT(*) > 5
# ORDER BY	sort the result	ORDER BY name
# LIMIT	limit the number of rows	LIMIT 10
# OFFSET	skip some rows	OFFSET 20
# DISTINCT	remove duplicates	SELECT DISTINCT city
# JOIN ... ON	combine tables	JOIN orders ON ...
# sql
# SELECT city, COUNT(*) AS total   -- SELECT clause
# FROM users                       -- FROM clause
# WHERE age > 18                   -- WHERE clause
# GROUP BY city                    -- GROUP BY clause
# HAVING COUNT(*) > 5              -- HAVING clause
# ORDER BY total DESC              -- ORDER BY clause
# LIMIT 10;                        -- LIMIT clause
# 📗 Part 2: Small explanation of each clause

# Q5. 🟢 ORDER BY, LIMIT, OFFSET
# ORDER BY: sorts the result
# LIMIT: returns only the first n rows
# OFFSET: skips the first n rows (used for pagination)
# sql
# SELECT * FROM movies ORDER BY id LIMIT 10 OFFSET 20;   -- page 3 (10 per page)

# Q6. 🟢 DISTINCT
# Removes duplicate rows from the result.

# 📙 Part 3: Trick questions

# Q8. 🟡 By default, does ORDER BY sort ASC or DESC?
# ASC (low to high, A to Z, oldest to newest).
# ORDER BY name is the same as ORDER BY name ASC.


# Q10. 🟡 Can I use a SELECT alias in WHERE?
# No, because WHERE runs before SELECT.
# But you can use the alias in ORDER BY, because it runs after SELECT.
# SELECT price * 2 AS double_price FROM movies WHERE double_price > 100;   -- ERROR
# SELECT price * 2 AS double_price FROM movies ORDER BY double_price;      -- works



# Q13. 🔴 Is DISTINCT applied to one column or the whole row?
# To the whole row (all selected columns together).
# SELECT DISTINCT city, age FROM users;   -- unique (city, age) pairs, not just unique city



# Q15. 🔴 What does ORDER BY 1 mean?
# It sorts by the first column in the SELECT list.
# It works, but using the column name is clearer and safer.
# SELECT name, city FROM users ORDER BY 2;   -- sorts by city