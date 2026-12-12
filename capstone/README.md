# Enterprise Agentic AI Capstone

Build an enterprise customer-intelligence workflow using Python, FastAPI, OpenAI, RAG, LangGraph, MCP, and observability.

## Target workflow

1. Receive a customer-analysis request through FastAPI.
2. Authenticate the caller and establish authorization context.
3. Classify intent and route work through a supervisor.
4. Retrieve authorized Salesforce/CRM information.
5. Search enterprise knowledge using RAG.
6. Analyze revenue and churn signals.
7. Apply policy checks and request human approval for sensitive actions.
8. Return a grounded report with source references.
9. Trace model, retrieval, graph, and tool operations.

## Suggested implementation

- `app/main.py`: FastAPI application.
- `agents/supervisor.py`: LangGraph orchestration.
- `tools/crm_tools.py`: CRM tool interfaces; start with mock data.
- `retrieval/rag.py`: ingestion and retrieval implementation.
- `api/schemas.py`: Pydantic request and response models.
- `tests/`: unit and integration tests.

## Security requirements

Do not treat model output as authorization. Enforce identity, record access, field filtering, tool allowlists, approval gates, audit logging, timeouts, and execution budgets in trusted code. Use synthetic data until the system is secured.
