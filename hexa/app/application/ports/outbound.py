# APLICACAO: porta de SAIDA (driven port / "secondary port").
# E o contrato do que a aplicacao PRECISA do mundo externo (aqui: guardar cursos).
# A aplicacao define a interface; a infraestrutura se adapta a ela (inversao de dependencia).
# Quem USA essa porta: o servico da aplicacao.
# Quem IMPLEMENTA essa porta: os adaptadores de saida (memoria, arquivo JSON, PostgreSQL...).
from abc import ABC, abstractmethod

from app.domain.curso import Curso


class CursoRepository(ABC):
    @abstractmethod
    def listar(self) -> list[Curso]:
        ...

    @abstractmethod
    def buscar_por_id(self, curso_id: int) -> Curso | None:
        ...

    @abstractmethod
    def salvar(self, curso: Curso) -> Curso:
        """Cria (se curso.id for None, gerando um id) ou substitui o curso. Retorna o curso salvo."""

    @abstractmethod
    def remover(self, curso_id: int) -> None:
        ...
