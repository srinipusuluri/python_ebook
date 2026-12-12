# Lesson 16: List Comprehensions

**Phase:** Phase 2 – Intermediate Python

## Learning objectives
- Transform and filter collections concisely.
- Use conditional and nested comprehensions.
- Create dictionary and set comprehensions.

## Core concepts

### Basic form
[expression for item in iterable] creates a new list.

### Filtering
Add if condition to retain selected items.

### Conditional expression
Use expression_if_true if condition else expression_if_false to choose each output value.

### Nested comprehensions
Useful for flattening nested lists, but can become difficult to read.

### Other comprehensions
Dictionary and set comprehensions create mappings and unique-value collections.

### Generator expressions
Use parentheses to produce values lazily instead of materializing a list.

## Run the example

```bash
python lesson.py
```

## Practical project

Build a Salesforce Data Transformation Engine that normalizes API records, filters active records, and creates lookup dictionaries.

Starter: `project_starter.py`

## Knowledge check

1. What does a list comprehension create?
2. How do you filter inside a comprehension?
3. How does a generator expression differ from a list comprehension?

## Homework

Transform a CRM dataset using list, dictionary, and set comprehensions; include a nested-list flattening exercise.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
