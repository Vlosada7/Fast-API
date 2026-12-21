# Ponto de entrada: so monta o app FastAPI (rotas + tratamento de erros).
# Nenhuma regra de negocio aqui.
from fastapi import FastAPI

from app.adapters.inbound.http import curso_router
from app.adapters.inbound.http.error_handlers import registrar_error_handlers


def create_app() -> FastAPI:
    app = FastAPI(
        title="API de cursos (arquitetura hexagonal)",
        version="0.0.1",
        description="Mesmo CRUD de cursos do module3, organizado em portas e adaptadores",
    )
    app.include_router(curso_router.router)
    registrar_error_handlers(app)
    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
