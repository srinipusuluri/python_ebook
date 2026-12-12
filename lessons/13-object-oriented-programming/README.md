# Lesson 13: Object-Oriented Programming

**Phase:** Phase 2 – Intermediate Python

## Learning objectives
- Model business entities using classes.
- Understand constructors, instance methods, and attributes.
- Apply encapsulation and properties.

## Core concepts

### Classes and objects
A class defines structure and behavior. An object is an instance of a class.

### __init__ and self
__init__ initializes instance state. self refers to the current instance.

### Class and instance attributes
Instance attributes belong to an object; class attributes are shared at the class level.

### Methods
Instance methods use self. Class methods use cls. Static methods do not receive an implicit instance or class.

### Encapsulation
Use public attributes and conventions such as _internal. Properties provide controlled access and validation.

### Design
Classes should represent cohesive responsibilities, not simply group unrelated functions.

## Run the example

```bash
python lesson.py
```

## Practical project

Build a Customer and Account Management System with Account, Contact, Opportunity, and CRMSystem classes.

Starter: `project_starter.py`

## Knowledge check

1. What does self represent?
2. What is the purpose of __init__?
3. How does a property help encapsulation?

## Homework

Create a Salesforce-style CRM object model and add methods for account summaries and opportunity totals.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
