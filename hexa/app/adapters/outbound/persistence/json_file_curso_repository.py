# ADAPTADOR DE SAIDA alternativo: implementa a MESMA porta CursoRepository, mas salvando num arquivo JSON.
# Ele existe para mostrar a troca de infraestrutura: dominio, servico e rotas continuam iguais;
# so muda qual adaptador o container (app/config/container.py) entrega.
# Num projeto real, aqui entraria um SqlAlchemyCursoRepository, por exemplo.
import json
from dataclasses import asdict
from pathlib import Path

from app.application.ports.outbound import CursoRepository
from app.domain.curso import Curso


class JsonFileCursoRepository(CursoRepository):
    def __init__(self, caminho: str | Path):
        self._caminho = Path(caminho)
        if not self._caminho.exists():
            self._escrever({})

    def listar(self) -> list[Curso]:
        return list(self._ler().values())

    def buscar_por_id(self, curso_id: int) -> Curso | None:
        return self._ler().get(curso_id)

    def salvar(self, curso: Curso) -> Curso:
        cursos = self._ler()
        if curso.id is None:
            curso.id = max(cursos, default=0) + 1
        cursos[curso.id] = curso
        self._escrever(cursos)
        return curso

    def remover(self, curso_id: int) -> None:
        cursos = self._ler()
        if cursos.pop(curso_id, None) is not None:
            self._escrever(cursos)

    # --- conversao entre o formato do arquivo e a entidade do dominio ---

    def _ler(self) -> dict[int, Curso]:
        dados = json.loads(self._caminho.read_text(encoding="utf-8"))
        return {int(curso_id): Curso(**valores) for curso_id, valores in dados.items()}

    def _escrever(self, cursos: dict[int, Curso]) -> None:
        dados = {str(curso_id): asdict(curso) for curso_id, curso in cursos.items()}
        self._caminho.write_text(json.dumps(dados, indent=2, ensure_ascii=False), encoding="utf-8")
