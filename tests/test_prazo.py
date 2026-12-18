from datetime import date, timedelta

import pytest

from src.gerenciador import GerenciadorTarefas
from src.models import Prioridade, Status


@pytest.fixture
def gerenciador(tmp_path):
    """Cria um gerenciador com banco temporário, isolado em cada teste."""
    return GerenciadorTarefas(tmp_path / "teste.db")


def test_criar_tarefa_com_prazo(gerenciador):
    prazo = date.today() + timedelta(days=3)
    tarefa = gerenciador.criar_tarefa("Entregar pedido", prazo=prazo)
    assert tarefa.prazo == prazo


def test_tarefa_sem_prazo_nao_esta_atrasada(gerenciador):
    tarefa = gerenciador.criar_tarefa("Sem prazo")
    assert tarefa.prazo is None
    assert tarefa.atrasada is False


def test_prazo_vencido_deixa_tarefa_atrasada(gerenciador):
    ontem = date.today() - timedelta(days=1)
    tarefa = gerenciador.criar_tarefa("Vencida", prazo=ontem)
    assert tarefa.atrasada is True


def test_prazo_futuro_nao_esta_atrasada(gerenciador):
    amanha = date.today() + timedelta(days=1)
    tarefa = gerenciador.criar_tarefa("No prazo", prazo=amanha)
    assert tarefa.atrasada is False


def test_prazo_de_hoje_nao_esta_atrasada(gerenciador):
    tarefa = gerenciador.criar_tarefa("Vence hoje", prazo=date.today())
    assert tarefa.atrasada is False


def test_tarefa_concluida_nao_esta_atrasada(gerenciador):
    ontem = date.today() - timedelta(days=1)
    tarefa = gerenciador.criar_tarefa("Vencida", prazo=ontem)
    concluida = gerenciador.atualizar_status(tarefa.id, Status.CONCLUIDO)
    assert concluida.atrasada is False


def test_editar_define_e_remove_o_prazo(gerenciador):
    tarefa = gerenciador.criar_tarefa("Tarefa")
    prazo = date.today() + timedelta(days=5)
    com_prazo = gerenciador.editar_tarefa(
        tarefa.id, "Tarefa", "", Prioridade.MEDIA, prazo
    )
    assert com_prazo.prazo == prazo
    sem_prazo = gerenciador.editar_tarefa(
        tarefa.id, "Tarefa", "", Prioridade.MEDIA, None
    )
    assert sem_prazo.prazo is None
