# LLM_API
Production ready Streaming LLM API

Clone the repo:
```bash
git clone https://github.com/mdasmar/LLM_API.git
```

Create a virtual environment:
```bash
uv venv
un init
```

Activate the Environment:
```bash
.venv\Scripts\activate
```

Add requirements.txt:
```
fastapi==0.165.0
jinja2==3.1.6
uvicorn==0.54.0
pydantic-settings==2.16.3
langchain-groq==1.2.1
```

Install the requirements:
```bash
uv add -r requirements.txt
```

Add Folder Structure:

LLM_API/
│
├── app.py
│
├── src/
│   └── llm_api/
│       ├── __init__.py
│       ├── config.py
│       ├── models.py
│       ├── security.py
│       ├── rate_limiter.py
│       └── services/
│           ├── __init__.py
│           └── llm_service.py
│
├── template/
│   └── index.html
│
├── static/
│   ├── app.js
│   └── style.css
│
├── requirements.txt
└── pyproject.toml

Run the application:
```bash
python app.py
```


