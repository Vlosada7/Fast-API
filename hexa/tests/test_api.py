# Testes do ADAPTADOR HTTP: sobem as rotas com TestClient, mas trocam a dependencia
# por um servico com repositorio novo e vazio (isolado a cada teste).
import pytest
from fastapi.testclient import TestClient

from app.adapters.outbound.persistence.in_memory_curso_repository import InMemoryCursoRepository
from app.application.services.curso_service import CursoService
from app.config.container import get_curso_use_cases
from main import app

CURSO = {"titulo": "Programação para Leigos", "aulas": 42, "horas": 56}


@pytest.fixture
def client():
    service = CursoService(repository=InMemoryCursoRepository())
    app.dependency_overrides[get_curso_use_cases] = lambda: service
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_crud_completo(client):
    resp = client.post("/cursos", json=CURSO)
    assert resp.status_code == 201
    assert resp.json() == {"id": 1, **CURSO}

    assert client.get("/cursos").json() == [{"id": 1, **CURSO}]
    assert client.get("/cursos/1").json()["titulo"] == CURSO["titulo"]

    resp = client.put("/cursos/1", json={**CURSO, "aulas": 50})
    assert resp.status_code == 200
    assert resp.json()["aulas"] == 50

    assert client.delete("/cursos/1").status_code == 204
    assert client.get("/cursos").json() == []


def test_404_vem_do_erro_de_dominio(client):
    resp = client.get("/cursos/99")
    assert resp.status_code == 404
    assert resp.json() == {"detail": "Curso 99 nao encontrado"}
    assert client.put("/cursos/99", json=CURSO).status_code == 404
    assert client.delete("/cursos/99").status_code == 404


def test_422_regra_de_negocio(client):
    resp = client.post("/cursos", json={**CURSO, "titulo": "Curso ruim"})
    assert resp.status_code == 422
    assert "3 palavras" in resp.json()["detail"]


def test_422_formato_invalido_pelo_pydantic(client):
    resp = client.post("/cursos", json={**CURSO, "aulas": "muitas"})
    assert resp.status_code == 422
