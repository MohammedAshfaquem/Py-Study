# Day 1: Updated Questions and Answers
# 🟢 Basic

# Q1. What is SQL and what are its use cases?
# SQL = Structured Query Language.
# It is the language used to talk to a database.
# Use cases:
# Create tables and databases
# Insert, update, and delete data
# Read data with filters and sorting
# Power backend apps (ticketing, banking, shopping)
# Make reports

# Q2. What is a database (DB) and what are its types?
# A DB is an organized collection of data stored on a computer.
# Types:
# Hierarchical DBMS: data is in a tree structure (parent → child).
# Network DBMS: data is in a graph structure, and one record can have many relationships.
# Relational DBMS (RDBMS): data is in tables with rows and columns (MySQL, PostgreSQL, Oracle).
# Object-Oriented DBMS: data is stored as objects (ObjectDB).
# NoSQL DBMS: data is in a non-table format (MongoDB, Redis).

# Q3. DBMS vs RDBMS
# DBMS	RDBMS
# Data stored as files	Data stored in tables
# No relation between data	Tables linked using keys
# Weak rules	Strong rules (constraints)
# Usually single user	Multi-user
# Example: file system	Example: PostgreSQL

# Q4. What is PostgreSQL and what are its key features?
# PostgreSQL is a free, open-source RDBMS.
# Key features:
# Free and open source
# Safe and reliable (ACID)
# Supports JSON/JSONB
# Many users can work at the same time (MVCC)
# Supports custom data types and extensions
# Supports views, triggers, and functions


# 🟡 Medium

# Q5. What is the difference between SQL and psql?
# SQL is the language.
# psql is the command-line tool where you type SQL.
# psql has its own shortcuts, which are not SQL:
# \l shows databases
# \dt shows tables
# \q quits

# Q6. What are the main categories of SQL commands?
# DDL (structure): CREATE, ALTER, DROP
# DML (data changes): INSERT, UPDATE, DELETE
# DQL (read data): SELECT
# DCL (permissions): GRANT, REVOKE
# TCL (transactions): COMMIT, ROLLBACK


# 🔴 Hard

# Q7. Why is PostgreSQL called an “object-relational” database?
# It is relational (tables), and it also has object-style features.
# It supports custom data types, arrays, and JSONB.
# It supports table inheritance.
# So it can handle more complex data than a basic RDBMS.

# Q8. What is MVCC and why does PostgreSQL use it?
# MVCC = Multi-Version Concurrency Control.
# PostgreSQL keeps multiple versions of a row instead of locking it.
# Readers don’t block writers, and writers don’t block readers.
# This makes it fast when many users work at the same time.

# Q9. When would you choose PostgreSQL over MongoDB?
# - PostgreSQL: Used for structured, relational data where we need relationships between tables, joins, and transactions.
# - MongoDB: Used for flexible, document-based data where the structure can change frequently.
# Example:
# - PostgreSQL → Banking, e-commerce, ticket booking.
# - MongoDB → Chat applications, social media, IoT.

# Q10. What is the difference between JSON and JSONB?
# JSON: stores the exact text, is slower to query, and can’t be indexed well.
# JSONB: stores a binary format, is faster to query, and supports indexing (GIN).
# Use JSONB in most projects.

# Q11. What is the order in which a SQL query runs?
# You are partly right. WHERE does run before SELECT, but FROM runs first of all.
# The order we write a query is different from the order the database runs it.
# Written order:

# sql
# SELECT name, COUNT(*)
# FROM bookings
# WHERE status = 'confirmed'
# GROUP BY name
# HAVING COUNT(*) > 1
# ORDER BY name
# LIMIT 10;

# Running order:

# FROM (and JOIN): pick the table first
# WHERE: filter the rows
# GROUP BY: group the rows
# HAVING: filter the groups
# SELECT: choose the columns
# ORDER BY: sort the result
# LIMIT: cut the result

# Why this matters:

# You can’t use a SELECT alias inside WHERE, because SELECT hasn’t run yet.
# WHERE filters rows before grouping, and HAVING filters after grouping.
# That’s why aggregates like COUNT() work in HAVING but not in WHERE.