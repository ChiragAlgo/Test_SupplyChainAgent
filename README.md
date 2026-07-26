# 🌍 Supply Chain AI Agent (Enterprise POC)

> **Tags:** `supply-chain`, `ai-agent`, `o9-integration`, `langchain`, `fastapi`, `postgres`

![Architecture](https://via.placeholder.com/800x400?text=Supply+Chain+AI+Agent+Architecture)

## 📋 Overview
This repository contains an Enterprise Proof of Concept (POC) for the **Supply Chain AI Agent**. The system autonomously interacts with the [o9 Solutions API](https://o9solutions.com/) to monitor global inventory, forecast demand anomalies, and orchestrate intelligent routing of supply using Large Language Models (LLMs) and heuristic solvers.

## 🏗️ Architecture

- **`src/agent.py`**: The cognitive core, built on LangChain. Employs a ReAct (Reason+Act) loop to interpret supply chain disruptions and select mitigation strategies.
- **`src/o9_client.py`**: A resilient HTTP client (with exponential backoff and circuit breaking) for interacting with o9 Enterprise Data APIs.
- **`src/db.py`**: PostgreSQL integration using SQLAlchemy for persisting audit logs, decision provenance, and supply chain graphs.
- **`src/config.py`**: Pydantic-based configuration management for strict environment validation.

## 🚀 Tech Stack
- **Language**: Python 3.11+
- **AI/Agents**: LangChain, OpenAI, LangSmith (for observability)
- **Data & Integrations**: requests (with Tenacity), Pydantic (data modeling)
- **Storage**: PostgreSQL, SQLAlchemy, pgvector (for semantic search over historical events)
- **Infrastructure**: Docker, Makefile

## 🛠️ Setup Instructions

### 1. Environment Configuration
Copy the template and fill in your credentials:
```bash
cp .env.example .env
```

### 2. Local Execution (Virtual Environment)
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py optimize-route --source "WH-NYC-01" --dest "WH-LA-05"
```

### 3. Docker Deployment
For an enterprise-grade execution, use the provided Docker setup:
```bash
make build
docker run --env-file .env supply-chain-agent:latest optimize-route --source WH-NYC-01 --dest WH-LA-05
```
