# Testes do DOMINIO: Python puro, sem FastAPI, sem banco.
import pytest

from app.domain.curso import Curso
from app.domain.exceptions import CursoInvalido


def test_cria_curso_valido():
    curso = Curso(titulo="Programação para Leigos", aulas=10, horas=20)
    assert curso.id is None
    assert curso.titulo == "Programação para Leigos"


@pytest.mark.parametrize(
    "titulo, mensagem",
    [
        ("Python Basico", "no minimo 3 palavras"),
        ("programação para leigos", "capitalizado"),
    ],
)
def test_titulo_invalido(titulo, mensagem):
    with pytest.raises(CursoInvalido, match=mensagem):
        Curso(titulo=titulo, aulas=10, horas=20)


def test_aulas_e_horas_devem_ser_positivas():
    with pytest.raises(CursoInvalido):
        Curso(titulo="Programação para Leigos", aulas=0, horas=20)
    with pytest.raises(CursoInvalido):
        Curso(titulo="Programação para Leigos", aulas=10, horas=0)
