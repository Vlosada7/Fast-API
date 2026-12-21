# CONFIGURACAO / "composition root": o unico lugar que conhece TODAS as camadas
# e liga as portas aos adaptadores concretos.
# Para trocar a persistencia, muda-se so este arquivo (ou a variavel de ambiente).
#
#   CURSO_REPOSITORY=memory  (padrao)  -> InMemoryCursoRepository
#   CURSO_REPOSITORY=json              -> JsonFileCursoRepository (arquivo em CURSOS_JSON_PATH)
import os
from functools import lru_cache

from app.adapters.outbound.persistence.in_memory_curso_repository import InMemoryCursoRepository
from app.adapters.outbound.persistence.json_file_curso_repository import JsonFileCursoRepository
from app.application.ports.inbound import CursoUseCases
from app.application.ports.outbound import CursoRepository
from app.application.services.curso_service import CursoService
from app.domain.curso import Curso


@lru_cache  # uma unica instancia durante a vida da aplicacao (senao a memoria zeraria a cada request)
def get_curso_repository() -> CursoRepository:
    tipo = os.getenv("CURSO_REPOSITORY", "memory")
    if tipo == "json":
        return JsonFileCursoRepository(os.getenv("CURSOS_JSON_PATH", "cursos.json"))
    if tipo == "memory":
        return InMemoryCursoRepository(
            cursos_iniciais=[
                Curso(titulo="Programação para Leigos", aulas=42, horas=56),
                Curso(titulo="Programação para Leigos v2", aulas=434, horas=562),
            ]
        )
    raise ValueError(f"CURSO_REPOSITORY invalido: {tipo!r} (use 'memory' ou 'json')")


def get_curso_use_cases() -> CursoUseCases:
    # Usado pelas rotas via Depends(). Nos testes da API basta sobrescrever com
    # app.dependency_overrides[get_curso_use_cases] = ...
    return CursoService(repository=get_curso_repository())
