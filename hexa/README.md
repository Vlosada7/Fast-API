# Hexa — FastAPI with Hexagonal Architecture (Ports & Adapters)

The same in-memory course CRUD from [module3](../module3/), rebuilt with **hexagonal architecture**. It's a small reference project to copy the structure from when starting a real API.

## The idea in one picture

```
          INBOUND ADAPTERS                 THE HEXAGON                    OUTBOUND ADAPTERS
       (drive the application)    (application + domain, no frameworks)  (driven by the application)

   ┌──────────────────────┐      ┌───────────────────────────────┐      ┌─────────────────────────┐
   │ HTTP (FastAPI)       │      │  Inbound port                 │      │ InMemoryCursoRepository │
   │  curso_router.py     │─────▶│   CursoUseCases               │      └─────────────────────────┘
   │  schemas.py          │      │        ▲ implemented by       │                  ▲
   │  error_handlers.py   │      │  CursoService ───────────────▶│ Outbound port    │ implements
   └──────────────────────┘      │        │ uses                 │  CursoRepository ┤
   ┌──────────────────────┐      │        ▼                      │                  │
   │ Tests (pytest)       │─────▶│  Domain: Curso + rules        │      ┌─────────────────────────┐
   └──────────────────────┘      │          DomainError          │      │ JsonFileCursoRepository │
                                 └───────────────────────────────┘      └─────────────────────────┘

                    container.py (composition root) decides which adapter plugs into each port
```

**The dependency rule:** arrows point **inward**. The domain imports nothing from the outside. The application imports only the domain. Adapters import the application and the domain. Only `config/container.py` knows every layer, because its job is to wire them together.

## Project structure

```
hexa/
├── main.py                                  # Builds the FastAPI app (router + error handlers)
├── app/
│   ├── domain/                              # 1. CORE: entities and business rules (pure Python)
│   │   ├── curso.py                         #    Curso dataclass + title/aulas/horas rules
│   │   └── exceptions.py                    #    DomainError, CursoInvalido, CursoNaoEncontrado
│   ├── application/                         # 2. USE CASES
│   │   ├── ports/
│   │   │   ├── inbound.py                   #    CursoUseCases: what the app can do
│   │   │   └── outbound.py                  #    CursoRepository: what the app needs from outside
│   │   └── services/
│   │       └── curso_service.py             #    CursoService implements CursoUseCases
│   ├── adapters/                            # 3. THE OUTSIDE WORLD
│   │   ├── inbound/http/                    #    FastAPI: routes, Pydantic schemas, error → HTTP mapping
│   │   │   ├── curso_router.py
│   │   │   ├── schemas.py
│   │   │   └── error_handlers.py
│   │   └── outbound/persistence/            #    Storage implementations of CursoRepository
│   │       ├── in_memory_curso_repository.py
│   │       └── json_file_curso_repository.py
│   └── config/
│       └── container.py                     # 4. WIRING: picks adapters, provides Depends()
├── tests/
│   ├── test_domain.py                       # domain alone, no FastAPI
│   ├── test_curso_service.py                # use cases with an in-memory repository
│   ├── test_json_file_repository.py         # the alternative adapter honors the same contract
│   └── test_api.py                          # HTTP adapter via TestClient + dependency_overrides
├── requirements.txt
└── README.md
```

## Each layer and its job

| Layer | Folder | Knows about | Never imports |
| ----- | ------ | ----------- | ------------- |
| Domain | `app/domain` | Only itself | FastAPI, Pydantic, databases |
| Application | `app/application` | Domain | FastAPI, Pydantic, concrete adapters |
| Inbound adapter | `app/adapters/inbound/http` | Application (inbound port), domain | Concrete outbound adapters |
| Outbound adapter | `app/adapters/outbound/persistence` | Application (outbound port), domain | FastAPI, other adapters |
| Config | `app/config` | Everything | — |

### Domain (`app/domain`)

- `Curso` is a **`dataclass`**, not a Pydantic model. The rules that were a Pydantic `@validator` in module3 (at least 3 words, not all lowercase) now live in `__post_init__`, along with "at least 1 class and 1 hour". They run however a `Curso` is created: from the API, a test or the database.
- Errors are plain exceptions (`CursoInvalido`, `CursoNaoEncontrado`). The domain has no idea what a `404` is.

### Application (`app/application`)

- **Ports are interfaces (`ABC`)**, owned by the application:
  - **Inbound port** `CursoUseCases`: the operations the outside world can request (`listar`, `buscar`, `criar`, `atualizar`, `remover`).
  - **Outbound port** `CursoRepository`: what the application needs from storage. The application defines it and the infrastructure adapts to it. This is dependency inversion.
- `CursoService` implements the inbound port and receives a `CursoRepository` in its constructor. It never knows which storage is behind it.

### Adapters (`app/adapters`)

- **Inbound / HTTP:** routes only translate HTTP into use-case calls and entities into responses. Pydantic schemas (`CursoIn`, `CursoOut`) live here, because they describe the **API contract**, not the business. Routes have no `try/except`: `error_handlers.py` maps `CursoNaoEncontrado → 404` and `CursoInvalido → 422`.
- **Outbound / persistence:** two implementations of the same port. `InMemoryCursoRepository` behaves like module3. `JsonFileCursoRepository` writes to a file. In a real project this is where a `SqlAlchemyCursoRepository` would go.

### Config (`app/config/container.py`)

The **composition root**. `get_curso_repository()` builds the chosen adapter once (`@lru_cache`), and `get_curso_use_cases()` is the FastAPI dependency the routes receive through `Depends()`. Switching storage changes only this file, or the environment variable below.

## A request, step by step (`POST /cursos`)

1. **FastAPI + `CursoIn`** check the JSON shape (types, `gt=0`). A malformed body gets a `422` from Pydantic.
2. **`curso_router.criar_curso`** calls `use_cases.criar(...)` on the inbound port.
3. **`CursoService.criar`** builds a `Curso`, and the domain checks the business rules. A rule violation raises `CursoInvalido`, which `error_handlers.py` turns into a `422`.
4. The service calls **`repository.salvar(curso)`** on the outbound port, and the configured adapter stores it and assigns the id.
5. The router maps the entity with **`CursoOut.from_domain`** and returns `201`.

## Running

```bash
cd hexa
python3.10 -m venv hexa-venv
source hexa-venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Docs at http://127.0.0.1:8000/docs.

### Switching the storage adapter

```bash
# Default: in memory, seeded with the two module3 courses
uvicorn main:app --reload

# JSON file (survives restarts); the file path is optional
CURSO_REPOSITORY=json CURSOS_JSON_PATH=cursos.json uvicorn main:app --reload
```

No domain, service or route code changes. That's the point of the architecture.

### Tests

```bash
python -m pytest -v
```

16 tests across the four layers. Only `test_api.py` touches FastAPI. It swaps the real dependency with `app.dependency_overrides[get_curso_use_cases]`, so every test gets a fresh, empty repository.

## Endpoints

| Method | Path                 | Description       | Success | Errors |
| ------ | -------------------- | ----------------- | ------- | ------ |
| GET    | `/cursos`            | List all courses  | 200     | —      |
| GET    | `/cursos/{curso_id}` | Get one course    | 200     | 404    |
| POST   | `/cursos`            | Create a course   | 201     | 422    |
| PUT    | `/cursos/{curso_id}` | Replace a course  | 200     | 404, 422 |
| DELETE | `/cursos/{curso_id}` | Delete a course   | 204     | 404    |

## Module3 vs Hexa

| Concern | module3 | hexa |
| ------- | ------- | ---- |
| Business rules | Pydantic `@validator` on the API schema | `Curso` dataclass in the domain |
| Data storage | Global `cursos` dict imported by the routes | `CursoRepository` port + swappable adapters |
| Logic location | Inside the route functions | `CursoService` (use cases) |
| 404 handling | `try/except` + `HTTPException` in each route | Domain exception → global handler |
| Dependency injection | `Depends(fake_db)` | `Depends(get_curso_use_cases)` returning a port |
| Testing | Needs the HTTP server | Domain and use cases tested without FastAPI |

## Checklist for a real project

1. Model the **domain** first: entities, rules and errors in pure Python.
2. Write the **ports**: the use cases (inbound) and what you need from outside (outbound, such as repositories, email or payment gateways).
3. Implement the **services** against the ports only.
4. Write the **adapters**: FastAPI routes and schemas in, database or external APIs out.
5. Wire everything in a single **container / composition root**.
6. Test from the inside out: domain → service (with an in-memory fake) → API.

Trade-off: there are more files and some duplication, such as entity vs schema and their mappers. That pays off when business rules grow or infrastructure changes. For a tiny throwaway API, the module3 style is fine.

## Tech stack

| Package  | Version |
| -------- | ------- |
| Python   | 3.10    |
| FastAPI  | 0.75.2  |
| Uvicorn  | 0.17.6  |
| Pydantic | 1.10.27 |
| pytest   | 9.2.0   |
| requests | 2.34.2 (needed by Starlette 0.17's `TestClient`) |
