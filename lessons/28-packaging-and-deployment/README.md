# Lesson 28: Packaging and Deployment

**Phase:** Phase 3 – Advanced Python

## Learning objectives
- Structure and package Python projects.
- Manage configuration and secrets safely.
- Deploy APIs with Docker and CI/CD.

## Core concepts

### Project layout
Separate application code, tests, configuration, and documentation.

### pyproject.toml
Stores project metadata, build settings, and tool configuration.

### Build artifacts
Wheels and source distributions package projects for installation.

### Configuration
Use environment variables and secret managers. Keep .env out of version control.

### FastAPI deployment
Run an ASGI application with Uvicorn and configure workers, health checks, and timeouts.

### Docker
A Dockerfile defines the image. Compose can run related services such as API, PostgreSQL, and Redis.

### CI/CD
Pipelines run linting, tests, builds, security checks, and deployments.

## Run the example

```bash
python lesson.py
```

## Practical project

Package and deploy a CRM API with environment configuration, Docker, automated tests, and a GitHub Actions CI pipeline.

Starter: `project_starter.py`

## Knowledge check

1. What is pyproject.toml used for?
2. Why should secrets not be committed?
3. What does a Docker image contain?

## Homework

Deploy a small FastAPI service in Docker and create a CI workflow that runs tests before building.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
