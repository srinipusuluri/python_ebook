# Lesson 27: Type Hints

**Phase:** Phase 3 – Advanced Python

## Learning objectives
- Annotate variables and functions.
- Use Optional, Union, TypedDict, Literal, Protocol, and generics.
- Apply static checking and runtime validation.

## Core concepts

### Basic hints
Annotate parameters and return values with types such as int, str, float, list[str], and dict[str, int].

### Optional values
Use T | None for a value that may be absent. Use Union when multiple alternatives are valid.

### TypedDict and Literal
TypedDict describes dictionary keys and value types; Literal restricts values to a known set.

### Generics
TypeVar and generic classes/functions allow reusable typed components.

### Protocol
Protocol supports structural typing: an object is compatible when it implements the required members.

### Tooling
mypy and Pyright perform static checks. Ruff can lint and format. Pydantic validates data at runtime.

### FastAPI
FastAPI uses type annotations and Pydantic models for request parsing and validation.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an Enterprise CRM Data Validation module with typed Account, Contact, Opportunity, and Case structures.

Starter: `project_starter.py`

## Knowledge check

1. What does T | None mean?
2. What does TypedDict describe?
3. What is the difference between static typing and runtime validation?

## Homework

Build a typed enterprise AI application with Pydantic input models and static type checking.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
