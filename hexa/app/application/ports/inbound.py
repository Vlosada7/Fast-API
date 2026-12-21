# APLICACAO: porta de ENTRADA (driving port / "primary port").
# E o contrato do que a aplicacao sabe fazer (os casos de uso).
# Quem USA essa porta: os adaptadores de entrada (API HTTP, CLI, consumidor de fila, testes...).
# Quem IMPLEMENTA essa porta: o servico da aplicacao (application/services/curso_service.py).
from abc import ABC, abstractmethod

from app.domain.curso import Curso


class CursoUseCases(ABC):
    @abstractmethod
    def listar(self) -> list[Curso]:
        ...

    @abstractmethod
    def buscar(self, curso_id: int) -> Curso:
        """Retorna o curso ou levanta CursoNaoEncontrado."""

    @abstractmethod
    def criar(self, titulo: str, aulas: int, horas: int) -> Curso:
        ...

    @abstractmethod
    def atualizar(self, curso_id: int, titulo: str, aulas: int, horas: int) -> Curso:
        """Substitui o curso ou levanta CursoNaoEncontrado."""

    @abstractmethod
    def remover(self, curso_id: int) -> None:
        """Remove o curso ou levanta CursoNaoEncontrado."""
