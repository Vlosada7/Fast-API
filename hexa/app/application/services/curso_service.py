# APLICACAO: o servico que implementa os casos de uso (porta de entrada).
# Ele orquestra o fluxo: cria/valida entidades do dominio e conversa com a porta de saida.
# Repare que ele recebe o repositorio pelo construtor e so conhece a INTERFACE CursoRepository:
# nao sabe se os dados estao em memoria, num arquivo ou num banco.
from app.application.ports.inbound import CursoUseCases
from app.application.ports.outbound import CursoRepository
from app.domain.curso import Curso
from app.domain.exceptions import CursoNaoEncontrado


class CursoService(CursoUseCases):
    def __init__(self, repository: CursoRepository):
        self._repository = repository

    def listar(self) -> list[Curso]:
        return self._repository.listar()

    def buscar(self, curso_id: int) -> Curso:
        curso = self._repository.buscar_por_id(curso_id)
        if curso is None:
            raise CursoNaoEncontrado(curso_id)
        return curso

    def criar(self, titulo: str, aulas: int, horas: int) -> Curso:
        curso = Curso(titulo=titulo, aulas=aulas, horas=horas)  # regras validadas aqui
        return self._repository.salvar(curso)

    def atualizar(self, curso_id: int, titulo: str, aulas: int, horas: int) -> Curso:
        self.buscar(curso_id)  # garante que existe (senao levanta CursoNaoEncontrado)
        curso = Curso(id=curso_id, titulo=titulo, aulas=aulas, horas=horas)
        return self._repository.salvar(curso)

    def remover(self, curso_id: int) -> None:
        self.buscar(curso_id)
        self._repository.remover(curso_id)
