# Lesson 25: Logging and Debugging

**Phase:** Phase 3 – Advanced Python

## Learning objectives
- Use Python logging effectively.
- Debug with breakpoints and tracebacks.
- Understand logs, metrics, and distributed traces.

## Core concepts

### Logging levels
DEBUG, INFO, WARNING, ERROR, and CRITICAL represent increasing severity.

### Structured logging
Include timestamps, severity, component, request ID, and safe contextual fields.

### Exceptions
logger.exception() records exception information inside an exception handler.

### Debugging
Use breakpoint(), pdb, and IDE breakpoints to inspect variables and execution.

### Profiling
time.perf_counter() measures elapsed time; cProfile identifies performance hotspots.

### Observability
Logs explain events, metrics quantify behavior, and traces show request paths across services.

### OpenTelemetry
Instrument services and propagate trace context across APIs, agents, and tools.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an Enterprise AI Monitoring System with application logs, request IDs, latency metrics, and distributed tracing.

Starter: `project_starter.py`

## Knowledge check

1. What does logger.exception() include?
2. What is the difference between metrics and traces?
3. What is a performance profiler used for?

## Homework

Instrument a RAG or API application with structured logging, latency metrics, and OpenTelemetry spans.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
