from datetime import date

from flask import Flask, abort, flash, redirect, render_template, request, url_for

from src.gerenciador import GerenciadorTarefas
from src.models import Prioridade, Status

app = Flask(__name__)
# Chave usada pelo Flask para exibir mensagens de aviso (apenas para desenvolvimento)
app.secret_key = "techflow-dev"

gerenciador = GerenciadorTarefas()


def ler_prazo(texto):
    """Converte o texto do campo de data em date (ou None se estiver vazio)."""
    if not texto:
        return None
    try:
        return date.fromisoformat(texto)
    except ValueError:
        raise ValueError("Prazo inválido.")


@app.route("/")
def index():
    """Página principal: mostra o painel, o formulário e a lista de tarefas."""
    tarefas = gerenciador.listar_tarefas()
    contagem = gerenciador.contar_por_status()
    total = sum(contagem.values())
    # Percentual de tarefas concluídas (evita dividir por zero)
    percentual = round(contagem[Status.CONCLUIDO] * 100 / total) if total else 0
    atrasadas = sum(1 for tarefa in tarefas if tarefa.atrasada)
    return render_template(
        "index.html",
        tarefas=tarefas,
        prioridades=Prioridade,
        statuses=Status,
        contagem=contagem,
        total=total,
        percentual=percentual,
        atrasadas=atrasadas,
    )


@app.route("/tarefas", methods=["POST"])
def criar():
    """Recebe o formulário e cria uma nova tarefa."""
    try:
        prioridade = Prioridade(request.form.get("prioridade", "MEDIA"))
        prazo = ler_prazo(request.form.get("prazo", ""))
        gerenciador.criar_tarefa(
            request.form.get("titulo", ""),
            request.form.get("descricao", ""),
            prioridade,
            prazo,
        )
    except ValueError as erro:
        flash(str(erro))
    return redirect(url_for("index"))


@app.route("/tarefas/<int:id_tarefa>/editar", methods=["GET", "POST"])
def editar(id_tarefa):
    """Mostra o formulário de edição (GET) e salva as alterações (POST)."""
    tarefa = gerenciador.buscar_tarefa(id_tarefa)
    if tarefa is None:
        abort(404)

    if request.method == "POST":
        try:
            prioridade = Prioridade(request.form.get("prioridade", "MEDIA"))
            prazo = ler_prazo(request.form.get("prazo", ""))
            gerenciador.editar_tarefa(
                id_tarefa,
                request.form.get("titulo", ""),
                request.form.get("descricao", ""),
                prioridade,
                prazo,
            )
            return redirect(url_for("index"))
        except ValueError as erro:
            flash(str(erro))

    return render_template("editar.html", tarefa=tarefa, prioridades=Prioridade)


@app.route("/tarefas/<int:id_tarefa>/excluir", methods=["POST"])
def excluir(id_tarefa):
    """Exclui a tarefa e volta para a página inicial."""
    if not gerenciador.excluir_tarefa(id_tarefa):
        abort(404)
    return redirect(url_for("index"))


@app.route("/tarefas/<int:id_tarefa>/status", methods=["POST"])
def mudar_status(id_tarefa):
    """Muda o status de uma tarefa e volta para a página inicial."""
    try:
        status = Status(request.form.get("status", ""))
    except ValueError:
        abort(400)  # status inválido
    if gerenciador.atualizar_status(id_tarefa, status) is None:
        abort(404)  # tarefa inexistente
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
