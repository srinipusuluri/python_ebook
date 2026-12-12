# Lesson 36: LangChain and LangGraph

**Phase:** Phase 4 – Python for AI Engineering

## Learning objectives
- Compose LLM applications with LangChain.
- Build retrieval and tool workflows.
- Orchestrate stateful agents with LangGraph.

## Core concepts

### LangChain
Provides model, prompt, parser, document, embedding, vector store, retriever, and tool integrations.

### LCEL
The pipe operator composes runnables. Common methods include invoke(), batch(), stream(), and async variants.

### Document workflow
Load documents, split them, embed chunks, store vectors, and retrieve relevant context.

### Tool calling
Tools expose typed functions. The model requests a tool; the application or ToolNode executes it.

### LangGraph
StateGraph organizes shared state, nodes, edges, conditional routing, loops, checkpoints, and interrupts.

### Persistence
Checkpointers save graph state by thread. Durable storage is required beyond in-memory development examples.

### Human-in-the-loop
Interrupt workflows for review or approval before sensitive actions.

### Observability
Trace model calls, retrieval, tools, graph nodes, retries, token use, and latency.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an Enterprise Salesforce Agentic RAG Workflow with CRM tools, document retrieval, conditional routing, human approval, checkpointing, and observability.

Starter: `project_starter.py`

## Knowledge check

1. What does LCEL's pipe operator compose?
2. What is a LangGraph node?
3. What does checkpointing preserve?

## Homework

Create a multi-node LangGraph workflow combining RAG, at least two tools, conditional routing, and a human approval step.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
