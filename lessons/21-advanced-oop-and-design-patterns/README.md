# Lesson 21: Advanced OOP and Design Patterns

**Phase:** Phase 3 – Advanced Python

## Learning objectives
- Apply SOLID principles.
- Recognize common design patterns.
- Use dependency injection and repository abstractions.

## Core concepts

### SOLID
Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, and Dependency Inversion guide maintainable designs.

### Composition
Favor composing collaborators when behavior should be replaceable or independently testable.

### Factory
Encapsulates object creation and selects an implementation.

### Strategy
Makes algorithms interchangeable behind a common interface.

### Observer
Notifies subscribers when an event occurs.

### Repository
Separates domain logic from data persistence.

### Dependency injection
Pass dependencies into a component rather than constructing hidden dependencies inside it.

## Run the example

```bash
python lesson.py
```

## Practical project

Build a Pluggable AI Agent Framework with interchangeable model providers, retrieval strategies, and event observers.

Starter: `project_starter.py`

## Knowledge check

1. What does the Strategy pattern enable?
2. What is dependency injection?
3. Which SOLID principle says a class should have one reason to change?

## Homework

Design an enterprise AI architecture using Repository, Factory, Strategy, and dependency injection patterns.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
