# Autonomous Software Engineering Agent

An AI-powered multi-agent software engineering system that uses Project Manager, Software Engineer, and Tester agents to automate software development workflows.

## Project Overview

The system is designed to automate the software development lifecycle using multiple specialized AI agents.

### Agents

1. Project Manager Agent
   - Analyzes development tasks
   - Assigns priorities
   - Assigns tasks to appropriate agents

2. Software Engineer Agent
   - Analyzes implementation requirements
   - Generates software implementation plans
   - Develops application components

3. Tester Agent
   - Reviews generated implementations
   - Performs structural and API testing
   - Reports PASS or FAIL status

## Key Features

- Multi-Agent Workflow
- Gemini Tool Calling
- RAG (Retrieval-Augmented Generation)
- FAISS Vector Database
- Hybrid Search
- FastAPI Backend
- Employee CRUD API
- Automated Testing
- Logging and Monitoring
- Evaluation Framework
- Docker Support
- OpenAPI Documentation

## RAG Architecture

Project knowledge is stored as documents and converted into embeddings.

FAISS is used for semantic similarity search.

The retrieved context is provided to the agents to improve project-specific decision making.

## Hybrid Search

The system combines:

- Keyword-based search
- Semantic vector search

This provides more relevant project knowledge retrieval.

## HR Management API

### Create Employee

POST /employees

### Get Employees

GET /employees

### Get Employee

GET /employees/{employee_id}

### Update Employee

PUT /employees/{employee_id}

### Delete Employee

DELETE /employees/{employee_id}

## Technologies

- Python
- FastAPI
- Pydantic
- LangChain
- Google Gemini
- Sentence Transformers
- FAISS
- Docker

## Project Structure

hr_backend/
    main.py
    requirements.txt
    openapi.json
    Dockerfile
    .dockerignore

## Installation

Install dependencies:

pip install -r requirements.txt

## Run FastAPI

uvicorn main:app --host 0.0.0.0 --port 8000

## API Documentation

Swagger UI:

/docs

ReDoc:

/redoc

## Docker

Build the image:

docker build -t autonomous-hr-agent .

Run the container:

docker run -p 8000:8000 autonomous-hr-agent

## Testing

The system includes:

- Python syntax testing
- CRUD endpoint testing
- API validation testing
- Agent workflow evaluation

## Evaluation

The evaluation framework calculates:

- Total tests
- Passed tests
- Failed tests
- Test accuracy
- Overall agent score

## Future Improvements

- Persistent database
- Authentication and authorization
- Advanced multi-agent orchestration
- Cloud deployment
- More sophisticated evaluation metrics
- Production monitoring

## Author

AI/ML Project


## System Architecture

The system follows a multi-agent software engineering workflow:

User
  |
  v
Project Manager Agent
  |
  v
Project Management Tool
  |
  v
Software Engineer Agent
  |
  +----> RAG + Hybrid Search + FAISS
  |
  v
FastAPI Backend
  |
  v
HR Management API
  |
  v
Tester Agent
  |
  +---- PASS ----> Evaluation Framework
  |
  +---- FAIL ----> Software Engineer

All major agents and the backend use Logging and Monitoring.

Docker is used to package the FastAPI backend.
