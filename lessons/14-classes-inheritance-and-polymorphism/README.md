# Lesson 14: Classes, Inheritance, and Polymorphism

**Phase:** Phase 2 – Intermediate Python

## Learning objectives
- Reuse behavior through inheritance.
- Override methods and apply polymorphism.
- Understand composition, duck typing, and abstract classes.

## Core concepts

### Inheritance
A child class can extend a parent class. super() invokes parent behavior.

### Overriding
A subclass can provide its own implementation of an inherited method.

### Polymorphism
Different object types can respond to the same interface in different ways.

### Multiple inheritance and MRO
Python supports multiple inheritance; method resolution order determines lookup order.

### Duck typing
Code can work with an object based on the methods it supports rather than its declared class.

### Abstract classes
abc.ABC and abstractmethod define interfaces that concrete subclasses must implement.

### Composition
Build complex objects from collaborating objects when a strict is-a relationship is not appropriate.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an Enterprise CRM Account Hierarchy with business accounts, individual accounts, shared behaviors, and polymorphic reporting.

Starter: `project_starter.py`

## Knowledge check

1. What does super() do?
2. What is polymorphism?
3. When is composition preferable to inheritance?

## Homework

Build an AI Agent Class Hierarchy with an abstract Tool base class and several concrete tools.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
