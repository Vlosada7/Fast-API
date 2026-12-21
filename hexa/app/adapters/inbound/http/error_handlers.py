# ADAPTADOR DE ENTRADA (HTTP): traduz erros do dominio para respostas HTTP.
# O dominio levanta CursoNaoEncontrado / CursoInvalido; so aqui isso vira 404 / 422.
# Se amanha a entrada for uma CLI, ela tera o seu proprio jeito de mostrar esses mesmos erros.
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.domain.exceptions import CursoInvalido, CursoNaoEncontrado


def registrar_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(CursoNaoEncontrado)
    async def curso_nao_encontrado(request: Request, exc: CursoNaoEncontrado):
        return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"detail": str(exc)})

    @app.exception_handler(CursoInvalido)
    async def curso_invalido(request: Request, exc: CursoInvalido):
        return JSONResponse(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, content={"detail": str(exc)})
