# DOMINIO: erros de regra de negocio.
# Sao excecoes Python puras: o dominio nao sabe o que e HTTP, status code ou FastAPI.
# Quem traduz esses erros para 404/422 e o adaptador HTTP (adapters/inbound/http/error_handlers.py).


class DomainError(Exception):
    """Base de todos os erros de negocio."""


class CursoInvalido(DomainError):
    """Os dados do curso quebram alguma regra de negocio."""


class CursoNaoEncontrado(DomainError):
    """Nao existe curso com o id informado."""

    def __init__(self, curso_id: int):
        self.curso_id = curso_id
        super().__init__(f"Curso {curso_id} nao encontrado")
