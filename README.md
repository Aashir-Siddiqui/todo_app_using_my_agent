# FastAPI Todo App

A simple todo application built with FastAPI and SQLite, with a plain HTML/JavaScript frontend.

## Features

- Create, list, get, update, and delete todos
- Toggle a todo's completed status
- Each todo has `id`, `title`, `description`, and `completed` (default `false`)
- SQLite database with path configurable via `DB_PATH` environment variable (defaults to `todos.db`)
- Plain HTML/JavaScript UI served from `/`
- 404 responses for missing todo IDs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/todos/` | Create a new todo (body: `{ title, description?, completed? }`) |
| `GET` | `/todos/` | List all todos |
| `GET` | `/todos/{id}` | Get a single todo by ID (404 if missing) |
| `PUT` | `/todos/{id}` | Update a todo (partial updates supported) |
| `PATCH` | `/todos/{id}/toggle` | Flip a todo's `completed` status |
| `DELETE` | `/todos/{id}` | Delete a todo (404 if missing) |
| `GET` | `/` | Serve the HTML UI |

## Setup

1. Clone or navigate to the project directory.
2. Create and activate a virtual environment:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the App

```bash
uvicorn app:app --reload
```

The API will be available at `http://127.0.0.1:8000` and the UI at `http://127.0.0.1:8000/`.

Set `DB_PATH` to use a different database file:

```bash
DB_PATH=my_todos.db uvicorn app:app --reload
```

## Running the Tests

Tests use `pytest` with `TestClient` and run against per-test temporary databases (never touch `todos.db`):

```bash
pytest -q
```

## Project Structure

```
app.py              # FastAPI application with SQLite backend
test_app.py         # Pytest tests
static/index.html   # Plain HTML/JavaScript frontend
requirements.txt    # Python dependencies
.gitignore          # Git ignore rules
README.md           # This file
```
