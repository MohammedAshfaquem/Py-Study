# 1️⃣ Keys (Overview)

# 🟢 What are keys in SQL?
# A key is a column (or group of columns) used to identify rows or link tables.
# Types: Primary, Foreign, Unique, Composite, Candidate, Alternate, Super.


# 2️⃣ Primary Key
# 🟢 What is a primary key?
# It uniquely identifies each row.
# PK = NOT NULL + UNIQUE. A table has only one PK.

# 🟢 Can a primary key be NULL?
# No. Error: null value in column "id" violates not-null constraint.

# 🟡 What happens if a primary key value is duplicated? Who raises the error?
# The insert or update is rejected.
# The database (PostgreSQL) raises the error, not your app.
# Error: duplicate key value violates unique constraint "users_pkey"
# In FastAPI/SQLAlchemy you receive it as IntegrityError and handle it there.
# sql
# INSERT INTO users (id, email) VALUES (1, 'a@x.com');
# INSERT INTO users (id, email) VALUES (1, 'b@x.com');  -- ERROR: duplicate key

# 🔴 What is a composite primary key?
# A PK made of more than one column. The combination must be unique.
# The same seat can exist in different shows, but not twice in the same show.


# 3️⃣ Unique Key

# 🟢 What is a unique key?
# Values can’t repeat in that column.

# 🟡 Can a unique key have NULL?
# Yes. PostgreSQL allows multiple NULLs, because NULL means “unknown”, so two NULLs are not equal.
# sql
# INSERT INTO users (email) VALUES (NULL);
# INSERT INTO users (email) VALUES (NULL);        -- allowed
# INSERT INTO users (email) VALUES ('ashik@gmail.com.com');
# INSERT INTO users (email) VALUES ('ashik@gmail.com');   -- ERROR: duplicate

# 🟡 Primary key vs unique key?
# Primary Key	Unique Key
# Only one per table	Many per table
# NULL not allowed	NULL allowed
# Identifies the row	Just prevents duplicates


# 4️⃣ Candidate, Alternate & Super Key

# 🟡 Are candidate key and primary key the same?
# Not exactly.
# Candidate keys are all columns that can identify a row uniquely.
# The primary key is the one candidate key you choose.

# 🟡 Is an alternate key unique?

# Yes. It is a candidate key that was not chosen as PK.
# In PostgreSQL you make it with UNIQUE (add NOT NULL if it must always have a value).

# 🔴 What is a super key?
# Any set of columns that identifies a row uniquely, even with extra columns.
# Example: id, or id + email, are both super keys. A candidate key is the smallest super key.

# 5️⃣ Foreign Key

# 🟢 What is a foreign key?
# A column that points to a key in another table and creates the relationship.
# CREATE TABLE bookings (
#     id      SERIAL PRIMARY KEY,
#     user_id INT REFERENCES users(id)   -- foreign key
# );

# 🟢 Can an FK connect only to a PK?
# Mostly yes, but not only.
# It can point to a primary key or any UNIQUE column.

# 🟡 Can a foreign key be NULL?
# Yes, unless the column is NOT NULL. NULL means “no related row”.

# 🟡 Why is a foreign key important?
# It keeps referential integrity, so you can’t add a booking for a user that doesn’t exist.
# Without it you can get orphan rows (child rows with no parent).

# 🟡 What is CASCADE?
# A change on the parent row is automatically applied to the child rows.
# sql
# user_id INT REFERENCES users(id) ON DELETE CASCADE
# Delete a user, and their bookings are deleted too.
# ON UPDATE CASCADE: if the parent key changes, the child key changes too.

# 🟡 Is CASCADE a foreign key action?
# Yes. It is one of the FK actions, written with ON DELETE or ON UPDATE.

# 🔴 What are foreign key actions?
# They define what the database does with child rows when the parent is deleted or updated.
# Action	When the parent is deleted...
# CASCADE	child rows are deleted too
# RESTRICT	delete is blocked
# NO ACTION	delete fails at the end of the statement (default)
# SET NULL	child FK becomes NULL
# SET DEFAULT	child FK becomes its default value


# 🔴 What does DROP TABLE ... CASCADE do?
# It drops the table and everything that depends on it (views, FK constraints).
# Without CASCADE, PostgreSQL gives an error if something depends on the table.
# Be careful in production.

# 6️⃣ Constraints

# 🟢 What are constraints?
# Rules on columns that keep data valid. Broken rules are rejected by the database.
# NOT NULL, UNIQUE, PRIMARY KEY, FOREIGN KEY, CHECK, DEFAULT
# CREATE TABLE movies (
#     id       SERIAL PRIMARY KEY,
#     title    VARCHAR(100) NOT NULL,
#     price    NUMERIC CHECK (price > 0),
#     language VARCHAR(20) DEFAULT 'English'
# );

# 🟡 What is the CHECK constraint?
# It makes sure a value follows a condition.

# 7️⃣ SERIAL

# 🟢 What is SERIAL?
# A PostgreSQL shortcut for an auto-increment integer column (1, 2, 3, ...).
# It creates a sequence and sets the default to nextval(...).
# Type	    Size	    Max
# SMALLSERIAL	2 bytes	32,767
# SERIAL	    4 bytes	about 2.1 billion
# BIGSERIAL	8 bytes	about 9.2 quintillion


# INSERT INTO tickets (movie, seat_no) VALUES ('Leo', 'A1');
# INSERT INTO tickets (movie, seat_no) VALUES ('Leo', 'A2');
# -- id | movie | seat_no
# --  1 | Leo   | A1
# --  2 | Leo   | A2

# 🔴 Does SERIAL guarantee no gaps?
# No. A failed or rolled-back insert still uses the number, and it is not given back.
# Ids can go 1, 2, 4, 5. Deleting rows doesn’t reset the counter.

# 🔴 SERIAL vs IDENTITY?

# SERIAL is the older way.
# GENERATED ALWAYS AS IDENTITY is the newer SQL-standard way (PostgreSQL 10+) and stops accidental manual ids.
# CREATE TABLE users (
#     id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY
# );