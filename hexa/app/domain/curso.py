# DOMINIO: a entidade Curso.
# Aqui fica o coracao da aplicacao: os dados e as regras de negocio.
# Regra de ouro: nenhum import de FastAPI, Pydantic, banco de dados ou qualquer lib externa.
# Por isso usamos dataclass (biblioteca padrao) em vez de BaseModel do Pydantic.
from dataclasses import dataclass

from app.domain.exceptions import CursoInvalido


@dataclass
class Curso:
    titulo: str
    aulas: int
    horas: int
    id: int | None = None  # None enquanto o curso ainda nao foi salvo

    def __post_init__(self):
        # As regras rodam sempre que um Curso e criado, venha ele da API, de um teste ou do banco.
        self._validar_titulo(self.titulo)
        if self.aulas <= 0:
            raise CursoInvalido("O curso deve ter pelo menos 1 aula")
        if self.horas <= 0:
            raise CursoInvalido("O curso deve ter pelo menos 1 hora")

    @staticmethod
    def _validar_titulo(titulo: str) -> None:
        # Mesma regra do @validator do module3, agora morando no dominio.
        if len(titulo.split()) < 3:
            raise CursoInvalido("O titulo deve ter no minimo 3 palavras")
        if titulo.islower():
            raise CursoInvalido("O titulo deve ser capitalizado")
