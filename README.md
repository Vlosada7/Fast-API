# Fast-API

My work from a FastAPI course, split into modules. Each module lives in its own folder with its own code, dependencies, virtual environment and README.

## Progress

| Module | Topic | Status |
| ------ | ----- | ------ |
| [Module 2](module2/) | Environment setup & first API | ✅ Done |
| Module 3 | — | ⏳ Upcoming |
| Module 4 | — | ⏳ Upcoming |
| Module 5 | — | ⏳ Upcoming |
| Module 6 | — | ⏳ Upcoming |
| Module 7 | — | ⏳ Upcoming |
| Module 8 | — | ⏳ Upcoming |

## Repository structure

```
Fast-API/
├── module2/
│   ├── main.py
│   ├── requirements.txt
│   └── README.md
└── README.md
```

Each module has its own virtual environment (`moduleN/moduleN-venv/`), which is ignored by Git.

## Running a module

```bash
cd moduleN
python3.10 -m venv moduleN-venv
source moduleN-venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

The API runs at http://127.0.0.1:8000, with interactive docs at http://127.0.0.1:8000/docs. See each module's README for its specific instructions.

---

## Modules

### Module 2 — Environment Setup & First API

📁 [`module2/`](module2/) · 📖 [README](module2/README.md)

Sets up an isolated Python environment for FastAPI and builds a first endpoint, run locally with Uvicorn and served with Gunicorn for deployment.

**Topics**

- Virtual environments with `venv`, including a specific Python version (`python3.10 -m venv`)
- Installing FastAPI and Uvicorn, and pinning dependencies with `pip freeze > requirements.txt`
- A minimal FastAPI app with one async `GET` endpoint
- Running with the Uvicorn CLI (`--reload`) and from code with `uvicorn.run()`
- Exposing the API to the local network with `host="0.0.0.0"`
- Production serving with Gunicorn and `uvicorn.workers.UvicornWorker`

**Endpoints**

| Method | Path   | Response                             |
| ------ | ------ | ------------------------------------ |
| GET    | `/msg` | `{"msg": "first call with FastAPI"}` |

**Stack:** Python 3.10 · FastAPI 0.75.2 · Uvicorn 0.17.6 · Pydantic 1.10
