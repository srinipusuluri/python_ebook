# Lesson 4: Input, Output, and Strings

**Phase:** Phase 1 – Python Fundamentals

## Learning objectives
- Collect input and display formatted output.
- Use string indexing, slicing, and methods.
- Build readable output with f-strings.

## Core concepts

### Input and output
input() returns text. Convert numeric input before calculations. print() supports multiple values and separators.

### Indexing and slicing
Strings are zero-indexed. Negative indexes count from the end. Slicing uses [start:stop:step], where stop is excluded.

### String methods
Common methods include strip(), lower(), upper(), title(), replace(), split(), join(), find(), and count().

### Formatting
f-strings embed expressions in strings and support formatting such as {salary:,.2f}.

## Run the example

```bash
python lesson.py
```

## Practical project

Create a command-line calculator that accepts two numbers and an operation, validates input, and displays a formatted result.

Starter: `project_starter.py`

## Knowledge check

1. What type does input() return?
2. What does text[0:4] select?
3. Which method removes leading and trailing whitespace?

## Homework

Build a contact-card generator that normalizes names, email addresses, and phone text before printing a formatted contact card.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
