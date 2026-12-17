# AI App Development

Hands-on projects and exercises for building AI applications with Python and FastAPI.

## Project Structure

```text
.
├── 02_fastapi/
│   └── main.py          # Sample FastAPI application
├── .gitignore
├── README.md
└── requirements.txt     # Python dependencies
```

## Setup

1. **Create a virtual environment** (Python 3.13+):
   ```zsh
   uv venv .venv --python 3.13 --seed
   ```

2. **Activate the virtual environment**:
   ```zsh
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```zsh
   pip install -r requirements.txt
   ```

## Running the FastAPI App

From the project root (with `.venv` activated):

```zsh
uvicorn main:app --app-dir 02_fastapi --reload
uvicorn llm_call:app --app-dir 02_fastapi --reload
```

Once running, open:
- **Root endpoint**: http://127.0.0.1:8000/
- **Query endpoint**: http://127.0.0.1:8000/test?name=Alice&age=30
- **Interactive API docs (Swagger UI)**: http://127.0.0.1:8000/docs

## Dev branch deployed