from flask import Flask, flash, redirect, render_template, request, url_for

from src.gerenciador import GerenciadorTarefas
from src.models import Prioridade

app = Flask(__name__)
# Chave usada pelo Flask para exibir mensagens de aviso (apenas para desenvolvimento)
app.secret_key = "techflow-dev"

gerenciador = GerenciadorTarefas()


@app.route("/")
def index():
    """Página principal: mostra o formulário e a lista de tarefas."""
    tarefas = gerenciador.listar_tarefas()
    return render_template("index.html", tarefas=tarefas, prioridades=Prioridade)


@app.route("/tarefas", methods=["POST"])
def criar():
    """Recebe o formulário e cria uma nova tarefa."""
    try:
        prioridade = Prioridade(request.form.get("prioridade", "MEDIA"))
        gerenciador.criar_tarefa(
            request.form.get("titulo", ""),
            request.form.get("descricao", ""),
            prioridade,
        )
    except ValueError as erro:
        flash(str(erro))
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)