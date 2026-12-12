# Lesson 20: Database Connectivity

**Phase:** Phase 2 – Intermediate Python

## Learning objectives
- Connect Python to relational databases.
- Execute safe SQL and manage transactions.
- Understand ORM and database choices for AI applications.

## Core concepts

### Relational databases
Tables contain rows and columns. Primary keys identify rows; foreign keys connect related tables.

### SQLite
sqlite3 provides a built-in database for learning and lightweight applications.

### Parameterized queries
Use placeholders rather than string concatenation to avoid SQL injection.

### Transactions
ACID properties describe atomicity, consistency, isolation, and durability. Commit successful work and roll back failures.

### Joins and aggregates
JOIN combines related tables; GROUP BY and aggregate functions summarize records.

### ORM
SQLAlchemy maps Python classes to database tables and can simplify persistence.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an Enterprise CRM Database Application with Account, Contact, and Opportunity tables, foreign keys, joins, and transactions.

Starter: `project_starter.py`

## Knowledge check

1. What is a primary key?
2. Why use parameterized SQL?
3. What does rollback() do?

## Homework

Build a CRM database challenge with relationships, joins, aggregates, indexes, and transaction handling.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
