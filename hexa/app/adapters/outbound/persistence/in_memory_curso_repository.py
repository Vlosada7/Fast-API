# ADAPTADOR DE SAIDA: implementa a porta CursoRepository guardando tudo num dicionario.
# Mesmo comportamento do module3 (dados somem quando o servidor reinicia).
from copy import deepcopy

from app.application.ports.outbound import CursoRepository
from app.domain.curso import Curso


class InMemoryCursoRepository(CursoRepository):
    def __init__(self, cursos_iniciais: list[Curso] | None = None):
        self._cursos: dict[int, Curso] = {}
        for curso in cursos_iniciais or []:
            self.salvar(curso)

    def listar(self) -> list[Curso]:
        return [deepcopy(c) for c in self._cursos.values()]

    def buscar_por_id(self, curso_id: int) -> Curso | None:
        curso = self._cursos.get(curso_id)
        # Devolvemos copias para ninguem alterar o "banco" sem passar pelo salvar()
        return deepcopy(curso) if curso else None

    def salvar(self, curso: Curso) -> Curso:
        if curso.id is None:
            curso.id = max(self._cursos, default=0) + 1
        self._cursos[curso.id] = deepcopy(curso)
        return curso

    def remover(self, curso_id: int) -> None:
        self._cursos.pop(curso_id, None)
