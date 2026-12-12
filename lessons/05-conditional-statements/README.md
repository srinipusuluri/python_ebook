# Lesson 5: Conditional Statements

**Phase:** Phase 1 – Python Fundamentals

## Learning objectives
- Use if, elif, and else.
- Combine conditions with logical operators.
- Avoid deeply nested and duplicated logic.

## Core concepts

### Branching
if runs a block when a condition is true. elif tests additional alternatives. else handles the remaining path.

### Nested conditions
Nested if statements are valid, but compound conditions or early returns can improve readability.

### Truthiness
Empty strings, empty collections, zero, and None are false-like. Most other objects are true-like.

### Conditional expressions
A compact expression such as status = 'Eligible' if score >= 70 else 'Not eligible' is useful for simple choices.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an AI Job Eligibility Checker using experience, required skills, certifications, and location constraints. Explain why each candidate qualifies or does not qualify.

Starter: `project_starter.py`

## Knowledge check

1. When does else execute?
2. How do and/or combine conditions?
3. What is a truthy value?

## Homework

Create a loan eligibility checker with multiple conditions and clear explanations for rejected applications.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
