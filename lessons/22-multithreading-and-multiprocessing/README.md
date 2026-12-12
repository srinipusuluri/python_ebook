# Lesson 22: Multithreading and Multiprocessing

**Phase:** Phase 3 – Advanced Python

## Learning objectives
- Distinguish concurrency from parallelism.
- Use thread and process executors.
- Prevent race conditions and coordinate workers.

## Core concepts

### Concurrency vs parallelism
Concurrency manages multiple tasks in overlapping time; parallelism executes tasks simultaneously.

### Threads
Threads share process memory and are useful for I/O-bound work such as network requests.

### Processes
Processes have separate memory and can use multiple CPU cores for CPU-bound work.

### GIL
Traditional CPython builds have a Global Interpreter Lock that affects Python bytecode parallelism; free-threaded builds change some assumptions.

### Executors
ThreadPoolExecutor and ProcessPoolExecutor simplify task submission and result collection.

### Synchronization
Locks, semaphores, events, conditions, and queues coordinate shared work.

## Run the example

```bash
python lesson.py
```

## Practical project

Build a Concurrent Enterprise API Processor that retrieves multiple endpoints, limits concurrency, and records failures.

Starter: `project_starter.py`

## Knowledge check

1. Which workload commonly benefits from threads?
2. Which executor is suited to CPU-bound Python tasks?
3. What does a Lock protect?

## Homework

Build a parallel data processing pipeline and compare sequential, threaded, and process-based execution.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
