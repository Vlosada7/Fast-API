# ADAPTADOR DE ENTRADA (HTTP): os schemas da API.
# Pydantic so existe nessa camada: ele descreve o JSON que entra/sai e gera a documentacao (/docs).
# O schema NAO e a entidade. Isso deixa voce mudar o contrato da API sem mexer no dominio, e vice-versa.
from pydantic import BaseModel, Field

from app.domain.curso import Curso


class CursoIn(BaseModel):
    """Corpo da requisicao de POST e PUT."""

    titulo: str = Field(..., example="Programação para Leigos")
    aulas: int = Field(..., gt=0, example=42)
    horas: int = Field(..., gt=0, example=56)


class CursoOut(BaseModel):
    """Corpo da resposta."""

    id: int
    titulo: str
    aulas: int
    horas: int

    @classmethod
    def from_domain(cls, curso: Curso) -> "CursoOut":
        # Mapper: entidade do dominio -> schema de resposta
        return cls(id=curso.id, titulo=curso.titulo, aulas=curso.aulas, horas=curso.horas)
