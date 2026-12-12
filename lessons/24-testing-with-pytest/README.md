# Lesson 24: Testing with pytest

**Phase:** Phase 3 – Advanced Python

## Learning objectives
- Write unit and integration tests.
- Use fixtures, parametrization, and mocks.
- Apply test-driven development and test AI workflows.

## Core concepts

### Test types
Unit, integration, functional, regression, performance, and end-to-end tests cover different scopes.

### pytest
pytest discovers test_*.py files and test_ functions. Assertions express expected behavior.

### Fixtures
Fixtures provide reusable setup and teardown. yield can separate setup from cleanup.

### Parametrization
pytest.mark.parametrize runs the same test with multiple inputs.

### Mocking
unittest.mock replaces external dependencies to make tests deterministic.

### Coverage and TDD
pytest-cov measures coverage. Red-Green-Refactor starts with a failing test, implements behavior, then improves design.

### AI testing
Evaluate retrieval relevance, groundedness, tool selection, safety, and output structure.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an Enterprise CRM Testing Framework covering business logic, API mocks, database integration, and AI response evaluation.

Starter: `project_starter.py`

## Knowledge check

1. What does pytest.raises() test?
2. What is a fixture?
3. What are the Red-Green-Refactor stages?

## Homework

Create an AI testing challenge with mocked tools, retrieval tests, output schema checks, and safety assertions.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
