# 🗓️ Day 2: Create, Insert, Update, Alter

# 1. Create 2 tables

# CREATE TABLE users (
#     id    SERIAL PRIMARY KEY,
#     name  VARCHAR(100) NOT NULL,
#     email VARCHAR(100) UNIQUE NOT NULL,
#     age   INT,
#     city  VARCHAR(50)
# );

# CREATE TABLE orders (
#     id         SERIAL PRIMARY KEY,
#     user_id    INT REFERENCES users(id),
#     product    VARCHAR(100) NOT NULL,
#     amount     NUMERIC(10,2) CHECK (amount > 0),
#     is_deleted BOOLEAN NOT NULL DEFAULT FALSE
# );

# 2. Insert 5 rows in each table

# INSERT INTO users (name, email, age, city) VALUES
# ('Samadev','samadev@x.com',20,'Kasaragod'),
# ('Anas','anas@x.com',50,'Kochi'),
# ('Afnas','afnas@x.com',30,'Kannur'),
# ('John','john@x.com',25,'Mumbai'),
# ('Sara','sara@x.com',28,'Kochi');

# INSERT INTO orders (user_id, product, amount, is_deleted) VALUES
# (1,'Laptop',500,FALSE),
# (1,'Mouse',200,FALSE),
# (2,'Phone',750,FALSE),
# (3,'Keyboard',300,TRUE),
# (NULL,'Cable',250,FALSE);
# Sara has no orders, and one order has no user. Both are needed for the join tasks on Day 5.

# 3. Update 2 rows in 1 query using CASE and SET
# UPDATE orders
# SET amount = CASE
#     WHEN id = 1 THEN 550
#     WHEN id = 2 THEN 250
# END
# WHERE id IN (1, 2);

# what is the difference between % and _ in pattern matching?

# SELECT * FROM users
# WHERE name LIKE 'A%';

# -- Names containing exactly 4 characters
# SELECT * FROM users
# WHERE name LIKE '____';

# 4. Update a field (column) name
# ALTER TABLE orders RENAME COLUMN product TO product_name;

# 5. Update a field data type
# ALTER TABLE orders ALTER COLUMN amount TYPE NUMERIC(12,2);

# 6. Update the table name

# sql
# ALTER TABLE orders RENAME TO customer_orders;

# ⚠️ Rename back after testing, or the later days won’t match:

# sql
# ALTER TABLE customer_orders RENAME TO orders;
# ALTER TABLE orders RENAME COLUMN product_name TO product;

# ✅ Check: 5 users, 5 orders, and the total of all amounts is 2100.

# 🗓️ Day 3: Sort, LIMIT, OFFSET
# Orders sorted by amount highest first: ORDER BY amount DESC.
# Top 3 orders: ORDER BY amount DESC LIMIT 3.
# Skip the first 2 and show the next 2: ORDER BY amount DESC LIMIT 2 OFFSET 2.
# Show only active orders: WHERE is_deleted = FALSE.
# SELECT * FROM orders ORDER BY amount DESC LIMIT 2 OFFSET 2;


# 🗓️ Day 4: Aggregates, GROUP BY, HAVING
# Aggregates in one query:
# SELECT COUNT(*), SUM(amount), AVG(amount), MIN(amount), MAX(amount)
# FROM orders;
# GROUP BY: total amount per user.


# SELECT user_id, SUM(amount) AS total
# FROM orders
# GROUP BY user_id;
# HAVING: only users whose total is above 500.

# SELECT user_id, SUM(amount) AS total
# FROM orders
# GROUP BY user_id
# HAVING SUM(amount) > 500;

# 🗓️ Day 5: JOINs (one simple example each)
# sql
# -- INNER: only matches
# SELECT u.name, o.product, o.amount
# FROM users u INNER JOIN orders o ON o.user_id = u.id;

# -- LEFT: all users (Sara shows NULL)
# SELECT u.name, o.product
# FROM users u LEFT JOIN orders o ON o.user_id = u.id;

# -- RIGHT: all orders (Cable shows NULL name)
# SELECT u.name, o.product
# FROM users u RIGHT JOIN orders o ON o.user_id = u.id;

# -- FULL: everything from both
# SELECT u.name, o.product
# FROM users u FULL OUTER JOIN orders o ON o.user_id = u.id;

# -- CROSS: every combination (5 x 5 = 25 rows)
# SELECT u.name, o.product
# FROM users u CROSS JOIN orders o;
# 🗓️ Day 6: View, Transaction, Subquery, Function, Cursor, Drop

# 1. Create a view

# CREATE VIEW active_orders AS
# SELECT id, product, amount
# FROM orders
# WHERE is_deleted = FALSE;

# SELECT * FROM active_orders;

# 2. Update a single field using the view

# UPDATE active_orders SET amount = 600 WHERE id = 1;
# SELECT amount FROM orders WHERE id = 1;   -- the real table changed

# 3. Simple transaction

# BEGIN;
# UPDATE orders SET amount = amount - 100 WHERE id = 1;
# UPDATE orders SET amount = amount + 100 WHERE id = 2;
# COMMIT;    -- try ROLLBACK; instead and check nothing changed

# 4. Subquery

# SELECT * FROM orders
# WHERE amount > (SELECT AVG(amount) FROM orders);

# 5. Create a SQL function with a variable and a cursor

# CREATE OR REPLACE FUNCTION total_active_amount()
# RETURNS NUMERIC AS $$
# DECLARE
#     total NUMERIC := 0;            -- variable
#     rec   RECORD;
#     cur   CURSOR FOR SELECT amount FROM orders WHERE is_deleted = FALSE;   -- cursor
# BEGIN
#     OPEN cur;
#     LOOP
#         FETCH cur INTO rec;
#         EXIT WHEN NOT FOUND;
#         total := total + rec.amount;
#     END LOOP;
#     CLOSE cur;
#     RETURN total;
# END;
# $$ LANGUAGE plpgsql;

# SELECT total_active_amount();

# 6. DROP

# CREATE TABLE orders_copy AS SELECT * FROM orders;
# DROP TABLE orders_copy;
# DROP VIEW active_orders;
# DROP FUNCTION total_active_amount();

# Teacher’s quick check

# Day	Student must show
# 2	2 tables with 5 rows each, CASE update, rename column, change type, rename table
# 3	DESC, LIMIT, OFFSET output
# 4	aggregates, GROUP BY, HAVING
# 5	all 5 joins
# 6	view update, transaction, subquery, function with variable and cursor, drops