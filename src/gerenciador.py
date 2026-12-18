from datetime import date, datetime

from src.database import CAMINHO_BANCO, conectar, criar_tabela
from src.models import Prioridade, Status, Tarefa


class GerenciadorTarefas:
    """Cuida de guardar e buscar as tarefas no banco de dados."""

    def __init__(self, caminho=CAMINHO_BANCO):
        self.caminho = caminho
        # Garante que a tabela existe antes de qualquer operação
        criar_tabela(self.caminho)

    def _linha_para_tarefa(self, linha):
        """Transforma uma linha do banco em um objeto Tarefa."""
        return Tarefa(
            id=linha["id"],
            titulo=linha["titulo"],
            descricao=linha["descricao"],
            prioridade=Prioridade(linha["prioridade"]),
            status=Status(linha["status"]),
            data_criacao=datetime.fromisoformat(linha["data_criacao"]),
            prazo=date.fromisoformat(linha["prazo"]) if linha["prazo"] else None,
        )

    def criar_tarefa(self, titulo, descricao="", prioridade=Prioridade.MEDIA, prazo=None):
        """Cadastra uma nova tarefa e devolve a tarefa criada."""
        if not titulo or not titulo.strip():
            raise ValueError("O título da tarefa é obrigatório.")

        conexao = conectar(self.caminho)
        cursor = conexao.execute(
            "INSERT INTO tarefas (titulo, descricao, prioridade, prazo) VALUES (?, ?, ?, ?)",
            (titulo.strip(), descricao, prioridade.value, prazo.isoformat() if prazo else None),
        )
        conexao.commit()
        novo_id = cursor.lastrowid
        conexao.close()
        return self.buscar_tarefa(novo_id)

    def buscar_tarefa(self, id_tarefa):
        """Devolve a tarefa com o id informado, ou None se não existir."""
        conexao = conectar(self.caminho)
        linha = conexao.execute(
            "SELECT * FROM tarefas WHERE id = ?", (id_tarefa,)
        ).fetchone()
        conexao.close()
        return self._linha_para_tarefa(linha) if linha else None

    def listar_tarefas(self):
        """Devolve todas as tarefas, com as mais prioritárias primeiro."""
        conexao = conectar(self.caminho)
        linhas = conexao.execute(
            """
            SELECT * FROM tarefas
            ORDER BY CASE prioridade
                WHEN 'ALTA' THEN 1
                WHEN 'MEDIA' THEN 2
                ELSE 3
            END, id
            """
        ).fetchall()
        conexao.close()
        return [self._linha_para_tarefa(linha) for linha in linhas]

    def editar_tarefa(self, id_tarefa, titulo, descricao, prioridade, prazo=None):
        """Atualiza os dados de uma tarefa. Devolve None se ela não existir."""
        if not titulo or not titulo.strip():
            raise ValueError("O título da tarefa é obrigatório.")

        conexao = conectar(self.caminho)
        cursor = conexao.execute(
            "UPDATE tarefas SET titulo = ?, descricao = ?, prioridade = ?, prazo = ? WHERE id = ?",
            (
                titulo.strip(),
                descricao,
                prioridade.value,
                prazo.isoformat() if prazo else None,
                id_tarefa,
            ),
        )
        conexao.commit()
        encontrada = cursor.rowcount > 0
        conexao.close()
        return self.buscar_tarefa(id_tarefa) if encontrada else None

    def excluir_tarefa(self, id_tarefa):
        """Apaga uma tarefa. Devolve True se apagou e False se ela não existia."""
        conexao = conectar(self.caminho)
        cursor = conexao.execute("DELETE FROM tarefas WHERE id = ?", (id_tarefa,))
        conexao.commit()
        apagou = cursor.rowcount > 0
        conexao.close()
        return apagou

    def atualizar_status(self, id_tarefa, status):
        """Muda o status de uma tarefa. Devolve None se ela não existir."""
        conexao = conectar(self.caminho)
        cursor = conexao.execute(
            "UPDATE tarefas SET status = ? WHERE id = ?",
            (status.value, id_tarefa),
        )
        conexao.commit()
        encontrada = cursor.rowcount > 0
        conexao.close()
        return self.buscar_tarefa(id_tarefa) if encontrada else None

    def contar_por_status(self):
        """Devolve quantas tarefas existem em cada status (inclusive zero)."""
        # Começa com todos os status zerados, para o painel nunca ficar sem coluna
        contagem = {status: 0 for status in Status}

        conexao = conectar(self.caminho)
        linhas = conexao.execute(
            "SELECT status, COUNT(*) AS total FROM tarefas GROUP BY status"
        ).fetchall()
        conexao.close()

        for linha in linhas:
            contagem[Status(linha["status"])] = linha["total"]
        return contagem
