import pytest

from src.gerenciador import GerenciadorTarefas
from src.models import Prioridade, Status


@pytest.fixture
def gerenciador(tmp_path):
    """Cria um gerenciador com banco temporário, isolado em cada teste."""
    return GerenciadorTarefas(tmp_path / "teste.db")


def test_criar_tarefa_com_valores_padrao(gerenciador):
    tarefa = gerenciador.criar_tarefa("Entregar marmitas")
    assert tarefa.id == 1
    assert tarefa.titulo == "Entregar marmitas"
    assert tarefa.prioridade == Prioridade.MEDIA
    assert tarefa.status == Status.A_FAZER


def test_criar_tarefa_sem_titulo_gera_erro(gerenciador):
    with pytest.raises(ValueError):
        gerenciador.criar_tarefa("   ")


def test_titulo_e_gravado_sem_espacos_nas_pontas(gerenciador):
    tarefa = gerenciador.criar_tarefa("  Conferir rota  ")
    assert tarefa.titulo == "Conferir rota"


def test_listar_ordena_por_prioridade(gerenciador):
    gerenciador.criar_tarefa("Baixa", prioridade=Prioridade.BAIXA)
    gerenciador.criar_tarefa("Alta", prioridade=Prioridade.ALTA)
    gerenciador.criar_tarefa("Media", prioridade=Prioridade.MEDIA)
    titulos = [t.titulo for t in gerenciador.listar_tarefas()]
    assert titulos == ["Alta", "Media", "Baixa"]


def test_buscar_tarefa_inexistente_devolve_none(gerenciador):
    assert gerenciador.buscar_tarefa(999) is None


def test_editar_tarefa(gerenciador):
    tarefa = gerenciador.criar_tarefa("Antigo")
    editada = gerenciador.editar_tarefa(
        tarefa.id, "Novo", "descricao nova", Prioridade.ALTA
    )
    assert editada.titulo == "Novo"
    assert editada.descricao == "descricao nova"
    assert editada.prioridade == Prioridade.ALTA


def test_editar_tarefa_inexistente_devolve_none(gerenciador):
    assert gerenciador.editar_tarefa(999, "X", "", Prioridade.BAIXA) is None


def test_editar_com_titulo_vazio_gera_erro(gerenciador):
    tarefa = gerenciador.criar_tarefa("Teste")
    with pytest.raises(ValueError):
        gerenciador.editar_tarefa(tarefa.id, "", "", Prioridade.MEDIA)


def test_excluir_tarefa(gerenciador):
    tarefa = gerenciador.criar_tarefa("Apagar")
    assert gerenciador.excluir_tarefa(tarefa.id) is True
    assert gerenciador.buscar_tarefa(tarefa.id) is None
    assert gerenciador.excluir_tarefa(tarefa.id) is False


def test_atualizar_status(gerenciador):
    tarefa = gerenciador.criar_tarefa("Mudar status")
    atualizada = gerenciador.atualizar_status(tarefa.id, Status.EM_PROGRESSO)
    assert atualizada.status == Status.EM_PROGRESSO


def test_atualizar_status_de_tarefa_inexistente(gerenciador):
    assert gerenciador.atualizar_status(999, Status.CONCLUIDO) is None


def test_contar_por_status(gerenciador):
    gerenciador.criar_tarefa("A")
    gerenciador.criar_tarefa("B")
    c = gerenciador.criar_tarefa("C")
    gerenciador.atualizar_status(c.id, Status.CONCLUIDO)
    contagem = gerenciador.contar_por_status()
    assert contagem[Status.A_FAZER] == 2
    assert contagem[Status.EM_PROGRESSO] == 0
    assert contagem[Status.CONCLUIDO] == 1
