# Lesson 7: Advanced Strings and Text Processing

**Phase:** Phase 1 – Python Fundamentals

## Learning objectives
- Clean and validate text.
- Use regular expressions for extraction.
- Prepare text for document and RAG pipelines.

## Core concepts

### Cleaning
strip(), lower(), replace(), split(), and join() normalize text. Normalize before comparing or searching.

### Validation
Methods such as isalpha(), isdigit(), isalnum(), isspace(), islower(), and isupper() help validate simple text patterns.

### Regular expressions
The re module supports patterns such as \\d for digits, \\w for word characters, and character classes. Use raw strings for patterns.

### Extraction
re.findall() returns all matches, re.search() finds the first match, and re.sub() replaces matching text.

### RAG preparation
Remove repeated whitespace, normalize headers, preserve useful structure, and avoid deleting meaning-bearing content.

## Run the example

```bash
python lesson.py
```

## Practical project

Build a Document Information Extractor that reads text, extracts email addresses, phone numbers, and dates, and writes normalized output to JSON.

Starter: `project_starter.py`

## Knowledge check

1. What does \\d match in regex?
2. What does re.sub() do?
3. Why preserve document headings during RAG cleaning?

## Homework

Create an employee-document extractor with validation, extraction, and a report of missing fields.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
