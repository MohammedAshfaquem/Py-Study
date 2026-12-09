# Q1. 🟢 What is a JOIN?
# A JOIN combines rows from two or more tables using a matching column (written with ON).
# We keep data in separate tables to avoid repeating it, and join them when we need it together.

# Q2. 🟢 What are the types of JOIN?

# JOIN	               Returns
# INNER JOIN	       only rows that match in both tables
# LEFT JOIN	           all left rows + matches (no match = NULL)
# RIGHT JOIN	       all right rows + matches (no match = NULL)
# FULL OUTER JOIN	   all rows from both tables
# CROSS JOIN	       every row with every row (no ON)


# Q3. 🟢 How many rows does CROSS JOIN return?
# Rows in A × rows in B. Here 4 × 4 = 16 rows.

# Q4. 🔴 How do you find users who have NO matching address?

# Use LEFT JOIN and filter where the right side is NULL.
# SELECT u.name
# FROM users u
# LEFT JOIN address a ON u.place = a.place
# WHERE a.id IS NULL;
# -- John

# Q5. 🔴 In a LEFT JOIN, what is the difference between a condition in ON and in WHERE?

# ON runs while joining, so all left rows are kept.
# WHERE runs after joining, so it removes rows, and the LEFT JOIN then acts like an INNER JOIN.
# sql
# -- keeps all users
# ... LEFT JOIN address a ON u.place = a.place AND a.place = 'Kerala';

# -- only Anas remains
# ... LEFT JOIN address a ON u.place = a.place WHERE a.place = 'Kerala';

# Q6. 🟢 What is a subquery and where can it be used?
# A query inside another query, written in ( ). Also called an inner or nested query.

# Q7. 🔴 Does the inner query always run first?
# Not always.
# Normal subquery: runs once, first.

# Q. 🔴 What is the difference between a subquery and a correlated subquery?

# Subquery: independent inner query. It does not use the outer table, can run alone, and runs once.
# Correlated subquery: dependent inner query. It uses a column from the outer query, cannot run alone, and runs once per outer row.
# sql

#                             Subquery	 Correlated subquery
# Uses outer table column?	No	         Yes
# Can run alone?	            Yes	         No
# Runs	                    Once	    Once per outer row

# On big tables, a JOIN is often faster than a correlated subquery.


# -- Subquery (runs once)
# SELECT name FROM users
# WHERE place IN (SELECT place FROM address);

# -- Correlated subquery (runs once per user, uses u.place)
# SELECT name,
#        (SELECT pincode FROM address a WHERE a.place = u.place) AS pincode
# FROM users u;