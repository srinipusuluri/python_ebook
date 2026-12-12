# Lesson 30: Pandas

**Phase:** Phase 4 – Python for AI Engineering

## Learning objectives
- Create and inspect Series and DataFrames.
- Clean missing, duplicated, and inconsistent data.
- Aggregate, merge, and prepare datasets.

## Core concepts

### Core structures
Series is one-dimensional; DataFrame is a labeled two-dimensional table.

### Input and output
Read and write CSV, Excel, JSON, and SQL data.

### Inspection
Use head(), tail(), shape, columns, dtypes, info(), and describe().

### Selection
Use loc for label-based selection and iloc for positional selection. Filter with Boolean conditions and query().

### Cleaning
Handle missing values with isna(), fillna(), and dropna(); inspect duplicates and convert data types.

### Analysis
Use groupby(), agg(), pivot_table(), merge(), and join().

### Scale
Read large files in chunks and prefer vectorized operations over row-wise apply where practical.

## Run the example

```bash
python lesson.py
```

## Practical project

Build a Salesforce CRM Data Quality and Analytics pipeline that cleans Accounts, Contacts, and Opportunities and produces business summaries.

Starter: `project_starter.py`

## Knowledge check

1. What is the difference between loc and iloc?
2. What does groupby() do?
3. How do you detect duplicate rows?

## Homework

Prepare a CRM dataset with missing-value treatment, duplicate removal, merges, aggregations, and a written data-quality report.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
