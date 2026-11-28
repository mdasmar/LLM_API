# LLM API

A FastAPI-based Streaming LLM API designed with production-oriented backend features such as API authentication, rate limiting, response streaming, caching, and error handling.

## Features

- Streaming and non-streaming responses
- API key authentication
- Configurable rate limiting
- Idempotency-based response caching
- Automatic retries and timeout handling
- Background chat logging
- Interactive web interface
- Environment-based configuration

## Tech Stack

- Python 3.13+
- FastAPI
- Uvicorn
- Pydantic
- Jinja2
- HTML, CSS and JavaScript
- uv (Python package manager)

## Project Structure

```
LLM_API/
├── src/
│   └── llm_api/
│       ├── services/
│       │   └── llm_service.py
│       ├── config.py
│       ├── models.py
│       ├── rate_limiter.py
│       └── security.py
├── static/
├── template/
├── app.py
├── requirements.txt
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mdasmar/LLM_API.git
cd LLM_API
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the root directory:

```env
APP_NAME=LLM_API
ENVIRONMENT=development
API_KEY=your_secret_api_key
LLM_MODEL=your_model_name
RATE_LIMIT=5
RATE_WINDOW_SECONDS=60
```

### 4. Run the application

```bash
uv run python app.py
```

The application will be available at:

- Web Interface: http://127.0.0.1:8080
- Swagger UI: http://127.0.0.1:8080/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Web interface |
| GET | `/health` | API health check |
| POST | `/v1/chat` | Non-streaming response |
| POST | `/v1/stream` | Streaming response |

## Authentication

Protected API endpoints require an API key in the request header.

```
X-API-KEY: your_secret_api_key
```

## Example Request

```json
{
    "message": "What is Artificial Intelligence?",
    "temperature": 0.7
}
```



GitHub: [mdasmar](https://github.com/mdasmar)
