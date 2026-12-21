# Fast-API

My work from a FastAPI course, split into modules. Each module lives in its own folder with its own code, dependencies, virtual environment and README.

## Progress

| Module | Topic | Status |
| ------ | ----- | ------ |
| [Module 2](module2/) | Environment setup & first API | ✅ Done |
| [Module 3](module3/) | CRUD API: routes, validation, dependencies & routers | ✅ Done |
| [Module 4](module4/) | CRUD with FastAPI & SQLAlchemy | ⏳ Upcoming |
| [Module 5](module5/) | CRUD with FastAPI & SQLModel | ⏳ Upcoming |
| [Module 6](module6/) | Security: authentication & authorization with FastAPI | ⏳ Upcoming |
| [Module 7](module7/) | Deploying FastAPI to a Linux cloud server with NGINX & PostgreSQL | ⏳ Upcoming |

**Extra study material**

| Folder | Topic |
| ------ | ----- |
| [Hexa](hexa/) | The module3 course CRUD rebuilt with hexagonal architecture (ports & adapters): a reference structure for real projects |

## Repository structure

```
Fast-API/
├── module2/
│   ├── main.py
│   ├── requirements.txt
│   └── README.md
├── module3/
│   ├── main.py
│   ├── models.py
│   ├── routes/
│   │   ├── curso_router.py
│   │   └── user_router.py
│   ├── requirements.txt
│   └── README.md
├── module4/               # CRUD with SQLAlchemy (in progress)
├── module5/               # CRUD with SQLModel (in progress)
├── module6/               # Authentication & authorization (in progress)
├── module7/               # Deploy with NGINX & PostgreSQL (in progress)
├── hexa/                  # Extra: hexagonal architecture reference app
│   ├── main.py
│   ├── app/
│   │   ├── domain/        # entities + business rules (pure Python)
│   │   ├── application/   # ports (interfaces) + services (use cases)
│   │   ├── adapters/      # inbound (FastAPI) and outbound (persistence)
│   │   └── config/        # composition root: wires ports to adapters
│   ├── tests/
│   ├── requirements.txt
│   └── README.md
└── README.md
```

Each module has its own virtual environment (`moduleN/moduleN-venv/`, or `hexa/hexa-venv/`), which is ignored by Git.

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

### Module 3 — Building a CRUD API: Routes, Validation, Dependencies & Routers

📁 [`module3/`](module3/) · 📖 [README](module3/README.md)

An in-memory CRUD API for courses. It covers every way a request carries data (path, query, header, body), validation with Pydantic, status codes and errors, dependency injection, docs customization, and splitting routes into files with `APIRouter`.

**Topics**

- Pydantic `BaseModel` schema (`Curso`) with a custom `@validator` (title needs at least 3 words and can't be all lowercase)
- Typed path params with `Path()` constraints (`gt`, `lt`) and documentation (`title`, `description`)
- Query params with `Query()`, optional params (`int | None = None`) and headers with `Header()`
- JSON request bodies validated by a Pydantic model
- Status codes (`201`, `204`) and `HTTPException` for `404`
- Dependency injection with `Depends()` (fake DB connection using `try/finally`)
- Docs customization: app `title`/`version`/`description`, endpoint `summary`/`description`/`response_model`
- Organizing endpoints with `APIRouter` + `app.include_router(..., tags=[...])`

**Endpoints**

| Method | Path                          | Description                         |
| ------ | ----------------------------- | ----------------------------------- |
| GET    | `/cursos`, `/v1/cursos`       | List all courses                    |
| GET    | `/cursos/{id}`, `/v1/cursos/{id}` | Get one course                  |
| POST   | `/cursos`, `/v1/cursos`       | Create a course                     |
| PUT    | `/cursos/{id}`, `/v1/cursos/{id}` | Replace a course                |
| DELETE | `/cursos/{id}`, `/v1/cursos/{id}` | Delete a course                 |
| GET    | `/usuarios`                   | Example users router                |
| GET    | `/calc`                       | Sum query params, read `X-Geek` header |

**Stack:** Python 3.10 · FastAPI 0.75.2 · Uvicorn 0.17.6 · Pydantic 1.10 · Gunicorn 27.0

---

## Extra: Hexagonal Architecture

📁 [`hexa/`](hexa/) · 📖 [README](hexa/README.md)

The same course CRUD from module3, reorganized with **hexagonal architecture (ports & adapters)**, as a template to follow when building a real API. Business rules live in a framework-free core. FastAPI and storage are plug-in adapters around it.

**Topics**

- The dependency rule: domain ← application ← adapters, with only the composition root knowing every layer
- Domain entity as a `dataclass` with its own rules (the module3 title validation moved out of Pydantic)
- Domain exceptions mapped to HTTP status codes in global `exception_handler`s instead of `try/except` in routes
- Inbound port (`CursoUseCases`) and outbound port (`CursoRepository`) as `ABC` interfaces
- Application service depending only on ports (dependency inversion via constructor injection)
- Pydantic schemas kept in the HTTP adapter as the API contract, with an entity → response mapper
- Two swappable persistence adapters (in-memory and JSON file), selected with `CURSO_REPOSITORY`
- Wiring with FastAPI `Depends()` + `@lru_cache`, and `dependency_overrides` for tests
- Layered tests with pytest: domain and use cases without FastAPI, API through `TestClient`

**Endpoints**

| Method | Path                 | Description      |
| ------ | -------------------- | ---------------- |
| GET    | `/cursos`            | List all courses |
| GET    | `/cursos/{curso_id}` | Get one course   |
| POST   | `/cursos`            | Create a course  |
| PUT    | `/cursos/{curso_id}` | Replace a course |
| DELETE | `/cursos/{curso_id}` | Delete a course  |

**Stack:** Python 3.10 · FastAPI 0.75.2 · Uvicorn 0.17.6 · Pydantic 1.10 · pytest
