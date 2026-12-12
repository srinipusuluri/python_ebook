# Python Masterclass — Complete 38-Lesson Code Repository

**Author:** Srinivasa Pusuluri  
**Focus:** Python foundations → data engineering → machine learning → LLM applications → RAG → LangChain/LangGraph → MCP → AI agents.

This repository accompanies the *Python Masterclass: Complete 38-Lesson E-Book*. It organizes the lesson code examples and project starting points into a reproducible, beginner-friendly source tree.

## About the book

**Python Masterclass – Complete 38-Lesson E-Book** by Srinivasa Pusuluri is a 56-page guide that takes you from the basics of Python to enterprise AI agents. It brings topics that are often taught separately, such as core Python, APIs, databases, machine learning, RAG, MCP and agents, into one connected learning path.

📘 **[Read the e-book (PDF)](https://github.com/srinipusuluri/python_ebook/blob/main/docs/Python_Masterclass_Complete_38_Lesson_EBook_revised.pdf)**

**Who it is for:** learners, developers, architects, Salesforce professionals and technology practitioners who want to move from Python basics to practical AI engineering.

**What each lesson includes:** learning objectives, core concepts, Python examples, a hands-on project, knowledge-check questions and homework. The examples use business scenarios involving CRM platforms, databases, cloud storage, knowledge bases and APIs.

## Curriculum

| Phase | Lessons | Coverage |
|---|---:|---|
| 1. Python Fundamentals | 01–10 | Syntax, types, operators, strings, conditions, loops, collections, functions, exceptions |
| 2. Intermediate Python | 11–20 | Files, modules, OOP, inheritance, functional tools, iterators, decorators, APIs, databases |
| 3. Advanced Python | 21–28 | Design patterns, concurrency, async, pytest, logging, performance, type hints, deployment |
| 4. Python for AI Engineering | 29–38 | NumPy, Pandas, Matplotlib, Scikit-learn, FastAPI, OpenAI, RAG, LangChain/LangGraph, MCP, agents |

## Repository layout

```text
python-masterclass-38-lessons/
├── lessons/
│   ├── 01-introduction-to-python/
│   │   ├── lesson.py
│   │   ├── project_starter.py
│   │   └── README.md
│   ├── ...
│   └── 38-ai-agents/
├── capstone/
│   ├── enterprise_agentic_ai/
│   └── README.md
├── tests/
├── requirements/
│   ├── base.txt
│   ├── data-science.txt
│   └── ai-engineering.txt
├── .env.example
├── .gitignore
└── README.md
```

## Quick start

Python 3.11+ is recommended.

```bash
git clone https://github.com/srinipusuluri/python2027.git
cd python2027
# The course code can be used independently from this directory.
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell
# .venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements/base.txt
python lessons/01-introduction-to-python/lesson.py
```

Install only the dependencies needed for a phase or lesson. AI/API examples require credentials and service configuration.

## Environment variables

Copy `.env.example` to `.env` and set only the credentials required by the lesson. Never commit `.env`, API keys, access tokens, or customer data.

## Run tests

```bash
python -m pip install pytest
pytest -q
```

## Notes on examples

- Examples use illustrative or mock business data.
- External endpoints use placeholders such as `api.example.com`; replace them with an authorized sandbox endpoint.
- OpenAI, LangChain, LangGraph, and MCP APIs evolve. Check the installed package versions and official documentation before running integrations.
- The MCP example uses the Python SDK's FastMCP v1-style interface; pin a compatible SDK version as shown in the lesson README.
- Tool-calling examples demonstrate the control flow. Production tools must independently enforce authentication, authorization, input validation, approval, rate limits, and audit logging.
- Some project starters are intentionally scaffolded so learners can implement the homework requirements.

## Learning workflow

1. Read the lesson README.
2. Run `lesson.py`.
3. Modify the example and experiment.
4. Complete `project_starter.py`.
5. Add tests for expected and failure behavior.
6. Record what you learned and any design trade-offs.

## Author

Srinivasa Pusuluri — Enterprise AI Architect  
AI • Salesforce • Agentic AI • Claude • MCP • RAG  
GitHub: https://github.com/srinipusuluri

