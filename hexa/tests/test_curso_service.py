# Testes dos CASOS DE USO: o servico recebe um repositorio em memoria pelo construtor.
# Nada de HTTP aqui: estamos testando a aplicacao pela porta de entrada.
import pytest

from app.adapters.outbound.persistence.in_memory_curso_repository import InMemoryCursoRepository
from app.application.services.curso_service import CursoService
from app.domain.exceptions import CursoInvalido, CursoNaoEncontrado


@pytest.fixture
def service():
    return CursoService(repository=InMemoryCursoRepository())


def test_criar_e_buscar(service):
    criado = service.criar("Programação para Leigos", aulas=10, horas=20)
    assert criado.id == 1
    assert service.buscar(1) == criado


def test_criar_com_titulo_invalido_nao_salva(service):
    with pytest.raises(CursoInvalido):
        service.criar("curso ruim demais", aulas=10, horas=20)
    assert service.listar() == []


def test_atualizar(service):
    service.criar("Programação para Leigos", aulas=10, horas=20)
    atualizado = service.atualizar(1, "Programação para Leigos v2", aulas=11, horas=21)
    assert atualizado.id == 1
    assert service.buscar(1).titulo == "Programação para Leigos v2"


def test_remover_e_ids_nao_se_repetem(service):
    service.criar("Primeiro Curso Legal", aulas=1, horas=1)
    service.criar("Segundo Curso Legal", aulas=1, horas=1)
    service.remover(1)
    novo = service.criar("Terceiro Curso Legal", aulas=1, horas=1)
    assert novo.id == 3
    assert [c.id for c in service.listar()] == [2, 3]


@pytest.mark.parametrize("acao", ["buscar", "remover"])
def test_curso_inexistente(service, acao):
    with pytest.raises(CursoNaoEncontrado):
        getattr(service, acao)(99)


def test_atualizar_inexistente(service):
    with pytest.raises(CursoNaoEncontrado):
        service.atualizar(99, "Programação para Leigos", aulas=1, horas=1)
