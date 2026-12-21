# Module 3 — Building a CRUD API: Routes, Validation, Dependencies & Routers

This module builds an in-memory CRUD API for courses. It covers path, query and header parameters, request bodies validated with Pydantic, error handling with HTTP status codes, dependency injection, customizing the auto-generated docs, and splitting routes into separate files with `APIRouter`.

## What I learned

- **Pydantic models as schemas**: defining the shape of a resource (`Curso`) and validating fields with `@validator`
- **Path parameters**: typed parameters (FastAPI converts them for you) and extra constraints and docs with `Path()` (`gt`, `lt`, `title`, `description`)
- **Query parameters**: required and optional query params, with constraints set by `Query()`
- **Headers**: reading a request header with `Header()` (`x_geek` maps to the `X-Geek` header)
- **Request body**: receiving and validating a JSON body by typing a parameter with a Pydantic model
- **HTTP status codes and errors**: `status_code=201` on create, `Response(status_code=204)` on delete, `HTTPException` for 404s
- **Dependency injection**: `Depends()` with a fake database dependency that "opens" and "closes" a connection around each request
- **Docs customization**: app `title`, `version` and `description`, plus per-endpoint `summary`, `description` and `response_model`
- **Organizing routes with `APIRouter`**: moving endpoints into `routes/` and registering them with `app.include_router()` and `tags`

## Project structure

```
module3/
├── main.py                # App setup, router registration and the original endpoints
├── models.py              # Curso schema + in-memory course list
├── routes/
│   ├── curso_router.py    # Course endpoints rebuilt with APIRouter under /v1
│   └── user_router.py     # Example users router
├── requirements.txt
└── README.md
```

`main.py` keeps the endpoints as they were first written. `routes/curso_router.py` repeats the same endpoints under `/v1` to show how they should be organized with a router in a real project.

## Tech stack

| Package  | Version |
| -------- | ------- |
| Python   | 3.10    |
| FastAPI  | 0.75.2  |
| Uvicorn  | 0.17.6  |
| Pydantic | 1.10.27 |
| Gunicorn | 27.0.1  |

## Data model

```python
class Curso(BaseModel):
    id: int | None = None
    titulo: str
    aulas: int
    horas: int
```

`titulo` (title) is validated by `@validator('titulo')`:

- it must have **at least 3 words**
- it **can't be all lowercase**

An invalid title returns `422 Unprocessable Entity` with the validation message. The data lives in memory, in the `cursos` list in `models.py`, so it resets every time the server restarts.

## Endpoints

### Courses (`main.py`)

| Method | Path                 | Description                                            | Success status |
| ------ | -------------------- | ------------------------------------------------------ | -------------- |
| GET    | `/cursos`            | List all courses                                       | 200            |
| GET    | `/cursos/{curso_id}` | Get one course (`curso_id` must be > 0 and < 3)        | 200            |
| POST   | `/cursos`            | Create a course from a JSON body                       | 201            |
| PUT    | `/cursos/{curso_id}` | Replace a course                                       | 200            |
| DELETE | `/cursos/{curso_id}` | Delete a course                                        | 204            |

### Courses v1 (`routes/curso_router.py`, tag `cursos`)

The same five operations, served under `/v1/cursos`.

### Users (`routes/user_router.py`, tag `users`)

| Method | Path        | Description                 |
| ------ | ----------- | --------------------------- |
| GET    | `/usuarios` | Placeholder users endpoint  |

### Calculator (`main.py`)

| Method | Path    | Description                                |
| ------ | ------- | ------------------------------------------ |
| GET    | `/calc` | Adds query params `a` + `b` (+ optional `c`) |

- `a` must be > 5 and `b` must be > 10 (`Query(gt=...)`)
- `c` is optional (`int | None = None`)
- prints the `X-Geek` request header to the console

Example request:

```bash
curl "http://127.0.0.1:8000/calc?a=6&b=11&c=1" -H "X-Geek: hello"
```

Example body for `POST /cursos`:

```json
{
  "titulo": "Python For Beginners",
  "aulas": 42,
  "horas": 56
}
```

## Key concepts

### Dependency injection

Every course endpoint depends on `fake_db`, which simulates opening and closing a database connection. FastAPI runs the dependency for each request. Code before `finally` runs first, and the `finally` block always runs:

```python
def fake_db():
    try:
        print("Opening database connection...")
        sleep(1)
    finally:
        print("Closing database connection")
        sleep(1)


@app.get("/cursos")
async def get_cursos(db: Any = Depends(fake_db)):
    ...
```

### Customizing the docs

```python
app = FastAPI(
    title="Api do curso",
    version="0.0.1",
    description="Uma api para estudo do FastAPI",
)

@app.get(
    "/cursos",
    summary="Returns all courses",
    description="Returns every course held in memory",
    response_model=dict[int, Curso],
)
```

These values show up in Swagger UI at `/docs` and in ReDoc at `/redoc`.

### Routers

```python
# routes/user_router.py
router = APIRouter()

@router.get("/usuarios")
async def get_users():
    ...

# main.py
app.include_router(curso_router.router, tags=["cursos"])
app.include_router(user_router.router, tags=["users"])
```

`tags` groups the endpoints into sections in the docs.

## Running

Run these commands from inside the `module3/` folder, because the modules are imported as `from models import ...`:

```bash
cd module3
python3.10 -m venv module3-venv
source module3-venv/bin/activate
pip install -r requirements.txt
```

Then either:

```bash
uvicorn main:app --reload
```

or:

```bash
python main.py
```

`python main.py` starts Uvicorn on `0.0.0.0:8000` with `reload=True` and `debug=True`, so the API is also reachable from other devices on the local network.

Docs: http://127.0.0.1:8000/docs
