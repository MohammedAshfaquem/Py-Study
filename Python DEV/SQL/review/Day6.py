# Q1. 🟢 What is a view? What are its benefits?

# A view is a virtual table made from a saved SELECT query.
# A normal view does not store data. It reads from the real tables every time you query it.
# Benefits:
# Simpler queries: hide complex joins behind a name
# Security: show only certain columns or rows
# Reusability: the same logic can be used in many places
# Readable code: main queries stay clean

# CREATE VIEW user_orders AS
# SELECT users.name, orders.product
# FROM users
# JOIN orders ON users.id = orders.user_id;

# SELECT * FROM user_orders;


# Q3. 🔴 Does a view store data? What is a materialized view?

# Normal view: stores only the query, so it always shows the latest data.
# Materialized view (PostgreSQL): stores the result on disk, so it is faster, but the data can become old until you refresh it.
# sql
# CREATE MATERIALIZED VIEW user_orders_mv AS
# SELECT users.name, orders.product
# FROM users JOIN orders ON users.id = orders.user_id;

# REFRESH MATERIALIZED VIEW user_orders_mv;
# View	Materialized view
# No data stored	Data stored
# Always latest	Needs REFRESH
# Slower for heavy queries	Faster for heavy queries


# Q4. 🔴 Can you update data through a view?

# Simple views (one table, no GROUP BY, DISTINCT, or aggregates) are updatable. INSERT, UPDATE, and DELETE on the view change the real table.
# Complex views (joins, aggregates) are not automatically updatable.
# Add WITH CHECK OPTION so changes through the view must still follow the view’s WHERE condition.
# sql
# CREATE VIEW adult_users AS
# SELECT id, name, age FROM users WHERE age >= 18
# WITH CHECK OPTION;

# UPDATE adult_users SET age = 10 WHERE id = 1; 

# Q4. 🟢 What is a transaction?
# A group of operations treated as one unit of work: all succeed, or none do.
# Example: a bank transfer. Debit 100 from A and credit 100 to B. If one step fails, both are undone.

# Q5. 🟢 What are the transaction commands?

# Command	                      Job
# BEGIN / START TRANSACTION	      start a transaction
# COMMIT	                      save all changes permanently
# ROLLBACK	                      undo all changes
# SAVEPOINT name	              create a checkpoint
# ROLLBACK TO SAVEPOINT name	  undo only up to that checkpoint
# RELEASE SAVEPOINT name	      remove a savepoint you don’t need
# sql
# BEGIN;
# UPDATE accounts SET balance = balance - 100 WHERE id = 1;
# UPDATE accounts SET balance = balance + 100 WHERE id = 2;
# COMMIT;      -- or ROLLBACK; if something went wrong

# Q6. 🟡 What is a SAVEPOINT? Give an example.

# It is a checkpoint inside a transaction. You can undo part of the work without cancelling everything.
# sql
# BEGIN;
# INSERT INTO orders (user_id, product) VALUES (1, 'Keyboard');
# SAVEPOINT sp1;
# INSERT INTO orders (user_id, product) VALUES (2, 'Monitor');   -- mistake
# ROLLBACK TO SAVEPOINT sp1;    -- undoes only the Monitor insert
# COMMIT;                       -- Keyboard is saved

# Q7. 🔴 What happens in PostgreSQL if you run a query without BEGIN? What if an error happens inside a transaction?

# Without BEGIN, every statement is its own transaction (auto-commit), so it is saved immediately.
# If an error happens inside a transaction block, PostgreSQL marks it as aborted. All further commands fail until you run ROLLBACK (or ROLLBACK TO SAVEPOINT).
# Error message: current transaction is aborted, commands ignored until end of transaction block.
# In SQLAlchemy, the session handles commit() and rollback() for you, and you call rollback() after an IntegrityError.
# 📙 Part 3: ACID

# Q8. 🟢 What is ACID?
# Property	Meaning	Example
# Atomicity	all operations complete, or none	debit and credit both happen, or neither
# Consistency	the database stays valid and follows all rules (constraints)	balance can’t become negative if a CHECK forbids it
# Isolation	transactions running together don’t disturb each other	two users booking the same seat
# Durability	once committed, data is permanent, even after a crash	committed booking is not lost on power failure

# Q9. 🟡 How does PostgreSQL keep Durability?

# It uses the WAL (Write-Ahead Log). Changes are written to the log first, then to the data files.
# After a crash, PostgreSQL replays the log and recovers all committed data.

# Q10. 🟡 What are dirty read, non-repeatable read, and phantom read?
# Problem	Meaning
# Dirty read	reading data that another transaction has not committed yet
# Non-repeatable read	reading the same row twice in one transaction and getting different values
# Phantom read	running the same query twice and getting new rows in the second result

# Q11. 🔴 What are isolation levels? Which one is the default in PostgreSQL?

# They control how much one transaction can see of another. A higher level is safer, but slower.
# Level	Dirty read	Non-repeatable read	Phantom read
# Read Uncommitted	possible*	possible	possible
# Read Committed (default)	not possible	possible	possible
# Repeatable Read	not possible	not possible	not possible in PostgreSQL
# Serializable	not possible	not possible	not possible
# *PostgreSQL treats Read Uncommitted the same as Read Committed, so dirty reads never happen in PostgreSQL.
# sql
# BEGIN ISOLATION LEVEL SERIALIZABLE;

