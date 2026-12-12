# Lesson 37: MCP Servers

**Phase:** Phase 4 – Python for AI Engineering

## Learning objectives
- Understand MCP hosts, clients, servers, tools, resources, and prompts.
- Build a Python MCP server.
- Connect MCP tools to agents and enterprise systems.

## Core concepts

### MCP
Model Context Protocol standardizes how AI applications connect to external capabilities.

### Architecture
A host contains an MCP client; the client connects to an MCP server that exposes tools, resources, and prompts.

### Tools
Executable operations such as account lookup, document search, and case creation.

### Resources
Addressable contextual data, often identified by URIs.

### Prompts
Reusable prompt templates exposed by a server.

### Transport
stdio is common for local process integrations; Streamable HTTP supports remote services.

### Security
Authenticate clients, authorize each operation, validate inputs, apply least privilege, and audit actions.

### Enterprise gateway
A gateway or control plane can centralize routing, identity, policy, registry, and observability.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an Enterprise MCP Integration Platform exposing Salesforce, AWS document search, PostgreSQL, and knowledge tools with authentication and monitoring.

Starter: `project_starter.py`

## Knowledge check

1. What does MCP standardize?
2. What is the difference between a tool and a resource?
3. Why is least privilege important?

## Homework

Build a Python MCP server with three tools, one resource, one prompt, an MCP client, Inspector testing, and a LangGraph integration.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
