
# Deployment Guide

## 1. Requirements

The project requires:

- Python 3.10+
- FastAPI
- Uvicorn
- Docker (optional)
- Google Gemini API key for Gemini-powered agent features

## 2. Install Dependencies

Open a terminal inside the hr_backend directory:

    pip install -r requirements.txt

## 3. Start the FastAPI Server

Run:

    uvicorn main:app --host 0.0.0.0 --port 8000

The API will be available on:

    http://localhost:8000

## 4. API Documentation

FastAPI automatically provides Swagger documentation:

    /docs

ReDoc documentation:

    /redoc

## 5. Docker Deployment

Build the Docker image:

    docker build -t autonomous-hr-agent .

Run the container:

    docker run -p 8000:8000 autonomous-hr-agent

## 6. Production Recommendations

For production deployment:

- Use environment variables for API keys.
- Use a persistent database.
- Enable authentication and authorization.
- Add HTTPS.
- Configure proper logging.
- Monitor API errors and performance.

## 7. Project Components

The system contains:

- Project Manager Agent
- Software Engineer Agent
- Tester Agent
- RAG pipeline
- FAISS vector database
- Hybrid search
- FastAPI backend
- Logging
- Evaluation framework
- Docker configuration
