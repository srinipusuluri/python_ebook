# Lesson 17: Iterators and Generators

**Phase:** Phase 2 – Intermediate Python

## Learning objectives
- Understand iterable and iterator protocols.
- Build custom iterators.
- Use yield for lazy processing.

## Core concepts

### Iterable vs iterator
An iterable can produce an iterator. An iterator implements __iter__() and __next__().

### StopIteration
Signals that an iterator has no more values.

### Generators
A generator function uses yield and suspends execution between values.

### Lazy evaluation
Generators can process large streams without storing all results in memory.

### yield from
Delegates iteration to another iterable or generator.

### Streaming
Generators are useful for CSV ingestion, document pipelines, and streaming responses.

## Run the example

```bash
python lesson.py
```

## Practical project

Build a Large-Scale RAG Document Processor that reads documents incrementally, chunks content, and streams batches to an embedding service.

Starter: `project_starter.py`

## Knowledge check

1. What does yield do?
2. What exception marks iterator exhaustion?
3. Why use generators for large files?

## Homework

Create a streaming data processor that reads JSONL, validates each record, and yields batches.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
