# Lesson 12: Modules and Packages

**Phase:** Phase 2 – Intermediate Python

## Learning objectives
- Organize code into modules and packages.
- Use imports and the main guard.
- Manage dependencies and virtual environments.

## Core concepts

### Modules
A module is a Python file. Import functions, classes, and constants from other modules.

### Main guard
if __name__ == '__main__' separates script execution from import behavior.

### Packages
A package groups related modules. __init__.py can define package initialization and public exports.

### pip
Use pip install, pip list, pip freeze, and requirements.txt to manage dependencies.

### Virtual environments
python -m venv .venv creates an isolated environment. Activate it before installing project packages.

### Project structure
Separate configuration, business logic, data access, and application entry points.

## Run the example

```bash
python lesson.py
```

## Practical project

Refactor a small CRM application into modules for accounts, contacts, reporting, validation, and the main application.

Starter: `project_starter.py`

## Knowledge check

1. What is a module?
2. Why use the main guard?
3. What problem does a virtual environment solve?

## Homework

Create a modular CRM package with at least four modules and a requirements.txt file.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
