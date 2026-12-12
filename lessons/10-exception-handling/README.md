# Lesson 10: Exception Handling

**Phase:** Phase 1 – Python Fundamentals

## Learning objectives
- Handle expected runtime errors.
- Use try, except, else, and finally.
- Raise and define custom exceptions.

## Core concepts

### try and except
Place risky operations in try and handle specific exceptions in except. Avoid bare except clauses.

### else and finally
else runs when no exception occurs. finally runs whether or not an exception occurs.

### raise
Raise exceptions when an input or business rule is invalid. Define custom exception classes for domain errors.

### Robust integrations
Handle timeouts, connection failures, invalid responses, and non-success HTTP status codes.

### Error strategy
Log enough context to diagnose a failure without exposing credentials or sensitive customer data.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an ATM Banking System with custom exceptions for insufficient funds, invalid PIN, invalid amount, and transaction limits.

Starter: `project_starter.py`

## Knowledge check

1. Why catch specific exceptions?
2. When does finally run?
3. How do you define a custom exception?

## Homework

Build a robust API data processor that handles timeouts, invalid JSON, HTTP errors, and missing fields.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
