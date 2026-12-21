# Module 2 — Environment Setup & First API

This module covers setting up an isolated Python environment for FastAPI, writing a first endpoint, running it locally with Uvicorn, and serving it with Gunicorn for deployment.

## What I learned

- Creating and managing virtual environments with `venv`, including picking a specific Python version
- Installing FastAPI and Uvicorn, and pinning dependencies with `requirements.txt`
- Creating a minimal FastAPI app with one async `GET` endpoint
- Running the app with the Uvicorn CLI (with hot reload) and from inside `main.py` with `uvicorn.run()`
- Making the API reachable from other devices on the local network (`host="0.0.0.0"`)
- Running the app in production with Gunicorn and Uvicorn workers

## Project structure

```
module2/
├── main.py            # FastAPI app with a single endpoint
├── requirements.txt   # Pinned dependencies
└── README.md
```

## Tech stack

| Package  | Version |
| -------- | ------- |
| Python   | 3.10    |
| FastAPI  | 0.75.2  |
| Uvicorn  | 0.17.6  |
| Pydantic | 1.10.27 |

## Endpoints

| Method | Path   | Description            | Response                             |
| ------ | ------ | ---------------------- | ------------------------------------ |
| GET    | `/msg` | Returns a test message | `{"msg": "first call with FastAPI"}` |

FastAPI also generates interactive docs automatically at `/docs` (Swagger UI) and `/redoc`.

## Setup

### 1. Create a virtual environment

```bash
python -m venv module2-venv
```

To use a specific Python version, call that interpreter instead:

```bash
python3.10 -m venv module2-venv
```

### 2. Activate it

```bash
source module2-venv/bin/activate
python --version   # check which Python the environment uses
```

To leave the environment:

```bash
deactivate
```

### 3. Install dependencies

From the existing `requirements.txt`:

```bash
pip install -r requirements.txt
```

Or from scratch, then save the installed packages:

```bash
pip install fastapi uvicorn
pip freeze > requirements.txt   # creates or updates the list
```

## Running the API

### With the Uvicorn CLI

```bash
uvicorn main:app --reload
```

`main:app` means "the `app` object in `main.py`". `--reload` restarts the server whenever the code changes.

### From `main.py`

`main.py` has an `if __name__ == "__main__":` block that starts Uvicorn programmatically, so the app can be run directly:

```bash
python main.py
```

```python
if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, log_level="info", reload=True)
```

The app is passed as the string `"main:app"` because `reload=True` needs an import string, not the app object.

The API is then available at http://127.0.0.1:8000/msg.

> **Tip:** change `host` to `"0.0.0.0"` to reach the API from other devices on the same Wi-Fi network (for example, a phone), using your computer's local IP address.

## Deployment with Gunicorn

Gunicorn manages several worker processes, and each one runs the app with Uvicorn's worker class. It is not listed in `requirements.txt`, so install it separately:

```bash
pip install gunicorn
```

Start the app with 4 workers:

```bash
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

- `-w 4` — number of worker processes
- `-k uvicorn.workers.UvicornWorker` — worker class that runs the ASGI app

> Gunicorn runs on Linux and macOS only, not on Windows.
