# Lesson 2: Variables and Data Types

**Phase:** Phase 1 – Python Fundamentals

## Learning objectives
- Declare variables and understand dynamic typing.
- Work with numeric, string, Boolean, and collection types.
- Convert values safely between types.

## Core concepts

### Variables
A variable is a name bound to an object. Python determines the type at runtime; the same name can be rebound to another type.

### Core types
int, float, str, and bool are common scalar types. list, tuple, set, and dict are built-in collections.

### Mutability
Lists, dictionaries, and sets are mutable. Strings and tuples are immutable. This distinction affects shared references and function behavior.

### Conversion
Use int(), float(), str(), and bool() where conversion is valid. Validate user input before converting.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an Employee Information System that stores employee name, role, salary, location, skills, and active status in a dictionary.

Starter: `project_starter.py`

## Knowledge check

1. Which type stores True or False?
2. Which collection is immutable?
3. What does int('15') return?

## Homework

Create three employee records using dictionaries. Print each employee's name, role, and skills, and calculate the average salary.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
