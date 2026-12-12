# Lesson 33: FastAPI

**Phase:** Phase 4 – Python for AI Engineering

## Learning objectives
- Build REST APIs with FastAPI.
- Validate request and response data with Pydantic.
- Deploy async, database-backed, and ML endpoints.

## Core concepts

### Application
FastAPI defines routes using decorators and generates OpenAPI documentation.

### Parameters
Path parameters identify resources; query parameters filter or control requests.

### Pydantic
Models validate incoming data and define response schemas.

### Errors
HTTPException communicates expected API errors with appropriate status codes.

### Dependencies
Dependency injection shares authentication, database sessions, and reusable services.

### Async
Use async endpoints for asynchronous I/O. Avoid blocking the event loop with synchronous long-running operations.

### Production
Add authentication, database transactions, logging, tests, health checks, Docker, and deployment configuration.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an Enterprise AI Service API with CRM endpoints, a model prediction endpoint, structured validation, authentication, and Docker.

Starter: `project_starter.py`

## Knowledge check

1. What does Pydantic validate?
2. What does HTTPException do?
3. When should an endpoint use async def?

## Homework

Build and test a production-style API with database persistence, authentication, error handling, and OpenAPI documentation.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
