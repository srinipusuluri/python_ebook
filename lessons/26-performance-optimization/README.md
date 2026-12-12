# Lesson 26: Performance Optimization

**Phase:** Phase 3 – Advanced Python

## Learning objectives
- Understand Big O complexity.
- Benchmark and profile Python code.
- Optimize memory, database, network, and numerical workloads.

## Core concepts

### Complexity
Common growth rates include O(1), O(log n), O(n), O(n log n), O(n²), and O(2ⁿ).

### Benchmarking
Use timeit for repeatable microbenchmarks and cProfile for whole-program profiling.

### Data structures
Use sets and dictionaries for efficient membership and lookup instead of repeated nested scans.

### Memory
Generators, chunking, and appropriate data types reduce memory pressure.

### Caching
functools.lru_cache can avoid repeated expensive computations when inputs are hashable and results remain valid.

### Vectorization
NumPy vectorized operations often outperform Python loops for numerical arrays.

### Systems
Batch database writes, add useful indexes, reuse HTTP sessions, and limit concurrency appropriately.

## Run the example

```bash
python lesson.py
```

## Practical project

Build a Python Performance Benchmarking Lab comparing list scans, dictionary lookup, generators, vectorization, and batched I/O.

Starter: `project_starter.py`

## Knowledge check

1. What is the typical complexity of dictionary lookup?
2. What does cProfile identify?
3. Why can generators reduce memory usage?

## Homework

Optimize an enterprise data processing task and document baseline, changes, and measured results.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
