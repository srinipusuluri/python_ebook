# Lesson 15: Lambda, map, filter, and reduce

**Phase:** Phase 2 – Intermediate Python

## Learning objectives
- Write concise lambda functions.
- Transform and filter iterables.
- Aggregate data with reduce.

## Core concepts

### Lambda
A lambda is a small anonymous function containing one expression.

### map
map(function, iterable) transforms each item and returns an iterator.

### filter
filter(function, iterable) keeps items for which the predicate is true.

### reduce
functools.reduce applies a function cumulatively to produce one result.

### Sorting
sorted(items, key=lambda ...) supports custom sort keys.

### Laziness
map and filter are lazy iterators; convert to list when materialized values are needed.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an Employee Analytics Engine that filters employees, transforms salaries, ranks performance, and calculates aggregates.

Starter: `project_starter.py`

## Knowledge check

1. What does map() return?
2. What does filter() select?
3. Which module provides reduce()?

## Homework

Build a sales analytics pipeline using map, filter, reduce, and custom sorting.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
