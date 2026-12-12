# Lesson 18: Decorators

**Phase:** Phase 2 – Intermediate Python

## Learning objectives
- Understand functions as first-class objects.
- Create decorators and closures.
- Apply decorators for logging, timing, retries, and authorization.

## Core concepts

### First-class functions
Functions can be assigned, passed as arguments, and returned from other functions.

### Closures
An inner function can retain access to variables from its enclosing function.

### Decorators
A decorator wraps a function to add behavior without changing its core implementation.

### Metadata
functools.wraps preserves the wrapped function's metadata.

### Parameterized decorators
A decorator factory accepts configuration, such as retry count or required role.

### Built-ins
classmethod, staticmethod, property, and lru_cache are common decorator examples.

## Run the example

```bash
python lesson.py
```

## Practical project

Build a reusable decorator library for API timing, structured logging, retries, and role-based access checks.

Starter: `project_starter.py`

## Knowledge check

1. What does a decorator wrap?
2. Why use functools.wraps?
3. What is a closure?

## Homework

Create decorators for timing, logging, retry with bounded attempts, and permission checks.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
