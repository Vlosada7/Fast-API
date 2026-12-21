# Teste do ADAPTADOR DE SAIDA alternativo: prova que ele cumpre o mesmo contrato do repositorio em memoria.
from app.adapters.outbound.persistence.json_file_curso_repository import JsonFileCursoRepository
from app.application.services.curso_service import CursoService


def test_service_funciona_igual_com_arquivo_json(tmp_path):
    caminho = tmp_path / "cursos.json"
    service = CursoService(repository=JsonFileCursoRepository(caminho))

    service.criar("Programação para Leigos", aulas=10, horas=20)
    service.atualizar(1, "Programação para Leigos v2", aulas=11, horas=21)

    # Um novo repositorio lendo o mesmo arquivo enxerga os dados (persistiu de verdade)
    outro_service = CursoService(repository=JsonFileCursoRepository(caminho))
    assert outro_service.buscar(1).titulo == "Programação para Leigos v2"

    outro_service.remover(1)
    assert outro_service.listar() == []
