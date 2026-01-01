# Twigg Financial Assistant

A FastAPI-based financial data assistant that uses LLMs to answer natural language queries about banking, mutual funds, and equity holdings.

## Features

- Natural language query processing using LLM
- PostgreSQL database for financial data storage
- Redis caching for improved performance
- Fully containerized with Docker
- Simple web UI for interaction

## Tech Stack

- **Backend**: FastAPI (Python)
- **Database**: PostgreSQL
- **Cache**: Redis
- **LLM**: OpenAI
- **Containerization**: Docker & Docker Compose

## Prerequisites

- Docker & Docker Compose installed
- LLM API key OpenAI running locally

## Quick Start

1. **Clone the repository**
   ```bash
   git clone 
   cd twigg-financial-assessment
   ```

2. **Set up environment variables and virtual environment**
   ```bash
   cp .env.example .env
   # Edit .env and add your API keys
   and 
   cp backend > virtualenv venv
   activate virtual env > venv/Scripts/activate
   ```

3. **Start all services**
   ```bash
   docker-compose up -d --build
   ```

4. **Access the application**
   - API: http://localhost:8000
   - Frontend: http://localhost:3000

## Project Structure

```
twigg-financial-assistant/
├── backend/           # FastAPI application
├── frontend/          # UI application
├── .gitignore
└── docker-compose.yml
```

## Example Queries

- "What's my total spending on food this month?"
- "Show me all my mutual funds with profit"
- "Which stocks are performing worst?"
- "What's my biggest expense category?"
