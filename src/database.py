import sqlite3
from pathlib import Path

# O arquivo do banco fica na raiz do projeto
CAMINHO_BANCO = Path(__file__).resolve().parent.parent / "tarefas.db"


def conectar(caminho=CAMINHO_BANCO):
    """Abre a conexão com o banco SQLite."""
    conexao = sqlite3.connect(caminho)
    # Permite acessar as colunas pelo nome (ex.: tarefa["titulo"])
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_tabela(caminho=CAMINHO_BANCO):
    """Cria a tabela de tarefas, caso ela ainda não exista."""
    conexao = conectar(caminho)
    conexao.execute(
        """
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descricao TEXT,
            prioridade TEXT NOT NULL DEFAULT 'MEDIA',
            status TEXT NOT NULL DEFAULT 'A_FAZER',
            data_criacao TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            prazo TEXT
        )
        """
    )
    # Bancos criados antes da mudança de escopo não têm a coluna "prazo"
    colunas = [c["name"] for c in conexao.execute("PRAGMA table_info(tarefas)")]
    if "prazo" not in colunas:
        conexao.execute("ALTER TABLE tarefas ADD COLUMN prazo TEXT")
    conexao.commit()
    conexao.close()


if __name__ == "__main__":
    criar_tabela()
    print("Banco de dados criado com sucesso!")
