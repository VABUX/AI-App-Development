# AI App Development

Hands-on projects and exercises for building AI applications with Python and FastAPI.

## Project Structure

```text
.
├── 02_fastapi/
│   ├── main.py          # Sample FastAPI application
│   ├── llm_call.py      # LLM (OpenRouter) estimate endpoint
│   └── .env.example     # Template for your local .env
│   └── llm_call.py      # FastAPI app that calls an LLM for a real estate estimation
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

4. **Create a local `.env` file with your API key**:

   The LLM endpoint (`llm_call.py`) needs an OpenRouter API key. Copy the example file and add your own key:
   ```zsh
   cp 02_fastapi/.env.example 02_fastapi/.env
   ```
   Then edit `02_fastapi/.env` and set your key, as shown in `.env.example`:
   ```text
   OPENROUTER_API_KEY=your_api_key_here
   ```
   The `.env` file is local only and must not be committed.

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