# Lesson 23: Asynchronous Programming

**Phase:** Phase 3 – Advanced Python

## Learning objectives
- Understand coroutines and the event loop.
- Use async/await and asyncio concurrency.
- Build asynchronous API and producer-consumer workflows.

## Core concepts

### Coroutines
async def defines a coroutine function. Calling it creates a coroutine object; await suspends until an awaitable completes.

### Event loop
The event loop schedules coroutines and switches tasks when they await.

### Concurrency
asyncio.gather() and create_task() run independent async operations concurrently.

### Async HTTP
httpx.AsyncClient supports asynchronous HTTP requests.

### Limits and timeouts
asyncio.Semaphore limits concurrent operations. Use timeouts and handle cancellation.

### Workload selection
Async is useful for I/O-bound tasks. Use processes for CPU-bound work; asyncio.to_thread() can offload blocking I/O.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an Async AI API Aggregator that calls multiple model and business APIs concurrently with limits, timeouts, and structured errors.

Starter: `project_starter.py`

## Knowledge check

1. What does await do?
2. Does async automatically make CPU-bound work parallel?
3. What does asyncio.Semaphore control?

## Homework

Build an asynchronous Salesforce/AI integration orchestrator with concurrent requests and safe cancellation.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
