# Lesson 38: AI Agents

**Phase:** Phase 4 – Python for AI Engineering

## Learning objectives
- Understand agent architecture and ReAct.
- Build tool-using agents and multi-agent workflows.
- Apply memory, RAG, evaluation, governance, and observability.

## Core concepts

### Agent anatomy
An agent combines a model, instructions, tools, state or memory, knowledge, orchestration, and guardrails.

### ReAct
Reason-and-Act patterns alternate between selecting an action, executing a tool, observing the result, and deciding what to do next.

### Tool calling
The model requests a tool; application code validates permissions and arguments, executes it, and returns the result.

### Patterns
Sequential, supervisor-specialist, parallel, evaluator-optimizer, and human-supervised patterns fit different tasks.

### Memory
Distinguish conversation history, working state, long-term memory, episodic memory, and semantic knowledge.

### Agentic RAG
Agents can rewrite queries, retrieve iteratively, evaluate evidence, and stop when evidence is insufficient.

### Frameworks
OpenAI Agents SDK, LangChain, LangGraph, CrewAI, Semantic Kernel, and AutoGen offer overlapping orchestration approaches.

### Governance
Apply identity, authorization, tool allowlists, approval gates, execution budgets, audit, and monitoring.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an Enterprise Agentic AI Platform with supervisor, CRM, research, analytics, and compliance agents; RAG; MCP; human approval; evaluation; tracing; and Docker deployment.

Starter: `project_starter.py`

## Knowledge check

1. What does ReAct stand for?
2. Why should tool execution be controlled by application code?
3. What is the purpose of a supervisor agent?

## Homework

Complete the capstone: implement an agent workflow, connect at least two tools, add RAG and MCP, enforce authorization, add approval for sensitive actions, and evaluate reliability.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
