# ADAPTADOR DE ENTRADA (HTTP): as rotas.
# Responsabilidade unica: traduzir HTTP <-> casos de uso.
#   1. recebe e valida o formato da requisicao (schemas)
#   2. chama a porta de entrada (CursoUseCases)
#   3. converte a entidade em resposta
# Nenhuma regra de negocio mora aqui. E nada de try/except: os erros do dominio
# viram respostas HTTP em error_handlers.py.
from fastapi import APIRouter, Depends, Path, Response, status

from app.adapters.inbound.http.schemas import CursoIn, CursoOut
from app.application.ports.inbound import CursoUseCases
from app.config.container import get_curso_use_cases

router = APIRouter(prefix="/cursos", tags=["cursos"])

CursoId = Path(..., title="ID do curso", gt=0)


@router.get("", response_model=list[CursoOut], summary="Lista todos os cursos")
def listar_cursos(use_cases: CursoUseCases = Depends(get_curso_use_cases)):
    return [CursoOut.from_domain(c) for c in use_cases.listar()]


@router.get("/{curso_id}", response_model=CursoOut, summary="Busca um curso pelo id")
def buscar_curso(curso_id: int = CursoId, use_cases: CursoUseCases = Depends(get_curso_use_cases)):
    return CursoOut.from_domain(use_cases.buscar(curso_id))


@router.post("", response_model=CursoOut, status_code=status.HTTP_201_CREATED, summary="Cria um curso")
def criar_curso(dados: CursoIn, use_cases: CursoUseCases = Depends(get_curso_use_cases)):
    curso = use_cases.criar(titulo=dados.titulo, aulas=dados.aulas, horas=dados.horas)
    return CursoOut.from_domain(curso)


@router.put("/{curso_id}", response_model=CursoOut, summary="Substitui um curso")
def atualizar_curso(
    dados: CursoIn,
    curso_id: int = CursoId,
    use_cases: CursoUseCases = Depends(get_curso_use_cases),
):
    curso = use_cases.atualizar(curso_id, titulo=dados.titulo, aulas=dados.aulas, horas=dados.horas)
    return CursoOut.from_domain(curso)


@router.delete("/{curso_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Remove um curso")
def remover_curso(curso_id: int = CursoId, use_cases: CursoUseCases = Depends(get_curso_use_cases)):
    use_cases.remover(curso_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
