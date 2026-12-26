# Retail Multi-Agent System — Method 2

## Project Overview

A hybrid retail multi-agent system combining custom Python
agents, n8n workflow orchestration, FastAPI, SQLite,
and a locally hosted large language model.

The project demonstrates practical AI Agent Engineering
for retail business automation.

## Architecture

User
  |
  v
n8n Chat Trigger
  |
  v
Hybrid Intent Detection
  |
  v
Agent Router
  |
  +-- Sales Agent
  +-- Support Agent
  +-- Inventory Agent
  +-- Marketing Agent
  |
  v
Response Aggregation
  |
  v
Final Response

## Features

- Custom Python agents
- Hybrid rule-based and LLM-based intent detection
- Multi-intent request processing
- Sequential multi-agent execution
- Product category extraction
- Support parameter extraction and validation
- Structured LLM output validation
- Agent-level error handling
- Partial failure management
- Response aggregation
- REST API integration
- Local LLM inference
- SQLite database integration
- Exportable n8n workflows

## Technology Stack

| Technology | Version |
|---|---|
| Python | 3.10.2 |
| n8n | 3.7.4 |
| Ollama | 0.40.1 |
| LLM | qwen2.5:3b |
| FastAPI | 0.162.5 |
| Docker Engine | 29.10.2 |
| Database | SQLite |
| Testing | Pytest |

## Project Structure

    Retail_Multi_Agent_Method_2/
    ├── agents/
    ├── api/
    ├── config/
    ├── core/
    ├── data/
    ├── tools/
    ├── tests/
    ├── workflows/
    │   └── docker/
    ├── scripts/
    ├── backups/
    ├── Dockerfile
    ├── docker-compose.yml
    ├── .dockerignore
    ├── .gitignore
    ├── .env.example
    ├── requirements.txt
    ├── requirements-lock.txt
    └── README.md

## Agents

### Sales Agent

Handles product information, prices, availability,
ingredients and purchase inquiries.

### Support Agent

Handles order inquiries, shipment tracking and
customer parameter validation.

### Inventory Agent

Provides stock reports, unavailable products
and inventory information.

### Marketing Agent

Provides promotional and marketing information
based on available products.

## API Endpoints

| Method | Endpoint |
|---|---|
| GET | / |
| GET | /health |
| POST | /chat |
| POST | /agents/sales |
| POST | /agents/support |
| POST | /agents/inventory |
| POST | /agents/marketing |

## Installation

Create a Python virtual environment:

    py -3.10 -m venv venv

Activate the environment:

    .\venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements-lock.txt

Create the environment configuration:

    Copy-Item .env.example .env

A compatible SQLite database must be provided at:

    data/retail.db

The private database is excluded from the public repository.

## Running the Project

Start Docker Desktop and Ollama.

Ensure the qwen2.5:3b model is available locally.

Start the Python backend:

    python -m uvicorn api.main:app --host 0.0.0.0 --port 8000

Start the existing n8n container:

    docker start n8n

Open n8n:

    http://localhost:5678

API documentation:

    http://localhost:8000/docs

## n8n Workflows

### Retail_Multi_Agent_Method_2

Independent API and agent integration testing.

### Retail_Multi_Agent_Router

Main workflow for hybrid intent detection,
agent routing, execution and response aggregation.

Import the JSON files from the workflows directory
into an existing n8n installation.

The default workflows target a Python backend
running on the Docker host.

## Testing

Run the Python tests:

    python -m pytest tests -v

Development test results:

- Existing test suite: 81 passed
- Additional sales price tests: 2 passed
- Independent agent API integration tested
- Multi-intent workflow tested
- Agent-level failure handling tested

The Python test results were recorded in separate runs.

## Deployment Status

The validated development architecture uses:

- n8n inside Docker
- Python backend on Windows
- Ollama on Windows
- Local SQLite database

Dockerfile, Docker Compose and container-compatible
workflow exports are provided for future deployment.

Full containerized deployment remains unverified
because the Python base image could not be downloaded.

The optional startup script is also unverified.

## Security and Privacy

Private environment files, databases, virtual
environments and backups are excluded from GitHub.

The current implementation is a development prototype.

Production deployment requires authentication,
authorization, secure network configuration and
additional operational testing.

## Backup and Portability

The local project includes exported n8n workflows,
dependency versions and private runtime backups.

The n8n backup was created successfully.
Backup restoration has not yet been tested.

## Author

Ehsan Beiranvand

AI Developer | LLM | RAG | AI Agent Engineering

## Project Status

Core implementation and development testing completed.
Production deployment and full containerization pending.
