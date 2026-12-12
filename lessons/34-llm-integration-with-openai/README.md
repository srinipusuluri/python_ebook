# Lesson 34: LLM Integration with OpenAI

**Phase:** Phase 4 – Python for AI Engineering

## Learning objectives
- Understand LLM APIs and tokens.
- Use the modern OpenAI Python SDK and Responses API.
- Implement structured outputs, streaming, embeddings, and tool calling.

## Core concepts

### LLM basics
Models generate tokens conditioned on input. Context windows, sampling, latency, and cost affect application design.

### SDK and credentials
Use the OpenAI Python SDK. Keep API keys in environment variables or a secret manager.

### Responses API
Use client.responses.create() for model responses and supported tools.

### Prompt engineering
Define clear instructions, context, constraints, and output requirements.

### Structured output
Use Pydantic-backed structured parsing when an application needs predictable fields.

### Streaming
Stream output events to reduce perceived latency and support interactive applications.

### Tool calling
The model requests a tool; trusted application code validates and executes it, then sends the result back.

### Embeddings
Embedding models map text to vectors for semantic similarity and retrieval.

### Reliability
Handle rate limits, connection failures, status errors, token usage, retries, and cost controls.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an AI Customer Support Intelligence application that classifies cases, summarizes issues, and returns validated structured output.

Starter: `project_starter.py`

## Knowledge check

1. What is an embedding?
2. Who executes a function tool requested by a model?
3. Why use structured outputs?

## Homework

Build an OpenAI-powered application with structured outputs, streaming, tool calling, usage monitoring, and error handling.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
