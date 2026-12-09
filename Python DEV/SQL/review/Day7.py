# 🟢 What is normalization?

# Normalization is the process of organizing data in a database to reduce redundancy (repetition) and improve data integrity.
# Key points:
# 🧹 Removes duplicate data: the same data isn’t stored in multiple places.
# 🔗 Creates relationships using foreign keys: large tables are broken into smaller related tables.
# 🛡️ Improves data integrity: a change in one place updates everywhere (no mismatch).
# 📈 Improves efficiency: uses less space and often improves query performance.

# Q2. 🟢 What is 1NF?

# Rule: each column should have atomic (indivisible) values.
# Before 1NF		After 1NF	
# Student	Subjects	Student	Subject
# Raj	Math, Science	Raj	Math
# 		Raj	Science

# Q3. 🟡 What is 2NF?

# Rules:
# Must be in 1NF.
# No partial dependency: all non-key columns must depend on the entire primary key, not part of it.
# This matters when the primary key is composite, for example (student_id, course_id).

# Q4. 🟡 What is 3NF?

# Rules:
# Must be in 2NF.
# No transitive dependency: a non-key column must not depend on another non-key column.
# StudentID	Name	DeptID	DeptName
# DeptName depends on DeptID, which is not the primary key, so it violates 3NF.
# Fix: move the department info to a separate table.

# Q5. 🔴 What is BCNF?

# A stricter version of 3NF.
# Rule: every determinant must be a candidate key.
# Used when 3NF still allows some anomalies because of composite or overlapping candidate keys.
# 📗 Part 2: Denormalization

# Q6. 🟡 What is denormalization?

# It is the opposite of normalization. It is used to make data retrieval faster by reducing the number of joins.
# Key points:
# 🔁 Adds redundant data: data is repeated intentionally across tables.
# 🔗 Reduces complex joins: queries become faster and simpler.
# ⚡ Improves read performance: useful for many reads and fewer writes (reporting systems).
# 🐢 May slow down writes: repeated data is harder and slower to update.

# Q7. 🔴 Normalization vs denormalization?

# Feature	Normalization	Denormalization
# Data redundancy	Reduced / eliminated	Intentionally added
# Query speed	Slower (joins needed)	Faster (fewer joins)
# Data integrity	High (less duplication)	Risk of inconsistency
# Use case	OLTP (transaction systems)	OLAP (reporting/analytics)
# Write speed	Fast	Slower
# 📙 Part 3: SQL Command Types

# Q8. 🟢 What are the types of SQL commands?

# Type	Commands	Purpose
# DDL	CREATE, ALTER, DROP, TRUNCATE	Define structure
# DML	INSERT, UPDATE, DELETE	Manipulate data
# DQL	SELECT	Retrieve data
# DCL	GRANT, REVOKE	Access control
# TCL	COMMIT, ROLLBACK, SAVEPOINT	Transaction handling

# Q9. 🟢 What is DDL?

# Data Definition Language. Used to create, modify, or delete database objects like tables, schemas, and views.
# CREATE: creates a new table or database
# ALTER: modifies an existing table structure
# DROP: deletes a table or database permanently

# Q10. 🟢 What are DML and DQL?

# DML (Data Manipulation Language): used to insert, update, and delete data.
# INSERT: add new records
# UPDATE: modify existing records
# DELETE: remove records from a table
# DQL (Data Query Language): used to retrieve data.
# SELECT: fetches data from one or more tables
# Your syllabus lists SELECT under DML, and many books do the same. Both are accepted.

# Q11. 🟡 What is DCL?

# Data Control Language. Used to control access (permissions) to the database.
# GRANT: gives permission to a user
# REVOKE: removes permission from a user

# Q12. 🟡 What is TCL?

# Transaction Control Language. Used to manage transactions.
# COMMIT: save all changes made during the transaction
# ROLLBACK: undo changes if an error occurs
# SAVEPOINT: set a point to roll back to later
# SET TRANSACTION: define properties of the transaction

# Q13. 🔴 DELETE vs TRUNCATE vs DROP?

# 	DELETE	TRUNCATE	DROP
# Type	DML	DDL	DDL
# Removes	selected rows	all rows	the whole table
# WHERE	Yes	No	No
# 📒 Part 4: DECLARE & Cursors

# Q14. 🟡 What is DECLARE?

# DECLARE is used to define variables or conditions, especially inside functions or scripts.
# In PostgreSQL it is used inside a DO block or a function. It is also used to declare a cursor.

# Q15. 🔴 What is a cursor? What are its steps and drawbacks?

# A cursor is a temporary pointer that allows row-by-row processing of a query result set.
# Normally SQL works on many rows at once. A cursor is used when you must handle each row individually.
# Steps:
# DECLARE the cursor: define the query and give it a name
# OPEN the cursor: execute the query and fill the cursor
# FETCH rows: retrieve rows one at a time
# CLOSE the cursor: release the result set
# DEALLOCATE the cursor: remove it completely from memory
# Drawbacks:
# Slower than set-based queries (UPDATE, SELECT)
# More resource-intensive
# Use only when necessary
# PostgreSQL note: plain SQL DECLARE already opens the cursor, so OPEN and DEALLOCATE are not used there (they belong to SQL Server and Oracle style). It must run inside a transaction.