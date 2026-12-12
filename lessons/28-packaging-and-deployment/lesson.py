"""Lesson 28: Packaging and Deployment."""

# Example Dockerfile for a FastAPI service
# FROM python:3.12-slim
# WORKDIR /app
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt
# COPY . .
# EXPOSE 8000
# CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

# Example commands:
# python -m venv .venv
# pip install -r requirements.txt
# docker build -t crm-api .
# docker run -p 8000:8000 --env-file .env crm-api
