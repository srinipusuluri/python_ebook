# Lesson 19: APIs and JSON

**Phase:** Phase 2 – Intermediate Python

## Learning objectives
- Understand REST and HTTP methods.
- Send requests and process JSON.
- Handle authentication, pagination, and API failures.

## Core concepts

### REST
REST APIs expose resources through HTTP. Common methods are GET, POST, PUT, PATCH, and DELETE.

### JSON
JSON represents objects, arrays, strings, numbers, Booleans, and null. Python's json module converts between JSON and Python values.

### HTTP status
2xx indicates success, 4xx client errors, and 5xx server errors. Check status codes and response bodies.

### Requests
The requests library supports parameters, headers, JSON bodies, sessions, timeouts, and exception handling.

### Authentication
Bearer tokens are commonly sent in the Authorization header. Store secrets outside source code.

### Pagination and reliability
Handle next-page links or cursors, rate limits, retries, timeouts, and idempotency.

## Run the example

```bash
python lesson.py
```

## Practical project

Build a Python CRM API Client supporting account retrieval, record creation, updates, pagination, authentication, and error handling.

Starter: `project_starter.py`

## Knowledge check

1. What is PATCH commonly used for?
2. Where should API tokens be stored?
3. Why implement pagination?

## Homework

Integrate with a sandbox or mock API and build a resilient client with timeouts, retries, and structured logging.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
