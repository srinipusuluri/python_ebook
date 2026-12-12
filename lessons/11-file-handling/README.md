# Lesson 11: File Handling

**Phase:** Phase 2 – Intermediate Python

## Learning objectives
- Read and write files safely.
- Work with CSV and JSON.
- Process larger files incrementally.

## Core concepts

### File modes
Common modes include r, w, a, x, r+, and binary modes. Choose carefully because w truncates an existing file.

### Context managers
Use with open(...) so files are closed reliably, including when exceptions occur.

### CSV
csv.reader, DictReader, writer, and DictWriter support row-oriented data exchange.

### JSON
json.load/dump work with file objects; loads/dumps work with strings. JSON is common for APIs and configuration.

### Large files
Process line by line or in chunks instead of loading a huge file entirely into memory.

### Paths
pathlib.Path provides portable path handling and file operations.

## Run the example

```bash
python lesson.py
```

## Practical project

Build a Persistent Employee Management System that stores records in JSON and supports CSV export and import.

Starter: `project_starter.py`

## Knowledge check

1. Why use with open()?
2. What is the difference between json.load() and json.loads()?
3. Why process large files in chunks?

## Homework

Build a file-based CRM with JSON persistence, CSV import/export, validation, and a JSONL streaming challenge.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
