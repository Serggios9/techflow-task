# TechFlow Task Manager

![CI](https://github.com/Serggios9/techflow-task/actions/workflows/ci.yml/badge.svg)

Sistema web de gerenciamento de tarefas para uma startup de logística, desenvolvido
com **metodologia ágil (Kanban)**, **testes automatizados** e **integração contínua**.
Projeto acadêmico de Engenharia de Software (TechFlow Solutions é uma empresa fictícia).

![Tela principal do sistema](docs/img/sistema.png)

## Funcionalidades

- Criar, listar, editar e excluir tarefas (CRUD completo)
- Prioridade (baixa, média, alta), com as mais críticas no topo da lista
- Status da tarefa: a fazer, em progresso e concluído
- Painel com a quantidade de tarefas por status e o percentual concluído
- Prazo de entrega, com destaque visual para tarefas atrasadas

![Tarefa atrasada em destaque](docs/img/atrasada.png)

## Tecnologias

| Finalidade | Ferramenta |
|---|---|
| Linguagem | Python |
| Framework web | Flask |
| Banco de dados | SQLite |
| Testes | Pytest |
| Qualidade de código | Flake8 |
| Integração contínua | GitHub Actions |
| Gestão do projeto | GitHub Projects (Kanban) |

## Como executar

Pré-requisitos: [Python 3](https://www.python.org/downloads/) e [Git](https://git-scm.com/).

```bash
# 1. Baixar o projeto
git clone https://github.com/Serggios9/techflow-task.git
cd techflow-task

# 2. Criar e ativar o ambiente virtual
python -m venv venv
venv\Scripts\activate          # Windows (PowerShell)
# source venv/bin/activate     # Linux / macOS

# 3. Instalar as dependências
pip install -r requirements.txt

# 4. Iniciar o sistema
python -m src.app
```

Depois, abra **http://127.0.0.1:5000** no navegador. O banco de dados (`tarefas.db`)
é criado automaticamente na primeira execução.

## Testes e qualidade

```bash
pytest -v    # roda os testes automatizados
flake8       # verifica o estilo do código
```

Os mesmos comandos rodam automaticamente no **GitHub Actions** a cada `push`.
O pipeline fica verde somente se o código passar no `flake8` e em todos os testes.

![Testes automatizados](docs/img/testes.png)

![Pipeline no GitHub Actions](docs/img/actions.png)

## Estrutura do projeto

```
techflow-task/
├── .github/workflows/ci.yml   # pipeline de integração contínua
├── docs/                      # diagramas UML e imagens
├── src/
│   ├── app.py                 # rotas do site (Flask)
│   ├── database.py            # conexão e tabela do SQLite
│   ├── gerenciador.py         # regras de negócio (CRUD, status, painel)
│   ├── models.py              # classes Tarefa, Prioridade e Status
│   └── templates/             # páginas HTML
├── tests/                     # testes automatizados
├── requirements.txt
└── README.md
```

## Modelagem

- [Diagrama de Casos de Uso](docs/casos-de-uso.png)
- [Diagrama de Classes](docs/diagrama-de-classes.png)

## Metodologia

O projeto foi conduzido com **Kanban**, usando o quadro do GitHub Projects com as
colunas *To Do*, *In Progress* e *Done*. Cada card é uma *issue*, e os commits
referenciam os cards (por exemplo, `closes #7`), o que liga o código ao planejamento.
Os commits seguem o padrão semântico (`feat`, `fix`, `docs`, `test`, `chore`, `ci`, `style`).

[Ver o quadro Kanban](https://github.com/users/Serggios9/projects/1)

![Quadro Kanban](docs/img/kanban.png)

## Escopo inicial

- Criar, listar, editar e excluir tarefas
- Definir prioridade (baixa, média, alta)
- Atualizar status (a fazer, em progresso, concluído)
- Painel com a quantidade de tarefas por status

## Mudança de escopo

**Data:** (17/12/2026)

**Solicitação do cliente:** após ver o sistema funcionando, a startup de logística
pediu que cada tarefa tenha um **prazo de entrega** e que as tarefas atrasadas
fiquem em destaque.

**Justificativa:** em uma operação de entregas, o horário é tão importante quanto
a prioridade. Sem prazo, a equipe não consegue saber o que está atrasado e corre
o risco de descumprir combinados com os clientes.

**Impacto no projeto:**
- Novo atributo `prazo` na classe `Tarefa` e na tabela do banco de dados
- Campo de prazo nos formulários de criar e editar
- Destaque visual para tarefas atrasadas e contador de atrasadas no painel
- Diagrama de classes atualizado e novos testes automatizados

**Como foi gerenciado:** como o projeto usa Kanban, a mudança entrou como um
novo card no quadro, sem precisar esperar o fim de um ciclo (sprint). O que já
estava pronto continuou funcionando.

## Autor

**Sérgio dos Santos Filho**, estudante de Análise e Desenvolvimento de Sistemas.

[LinkedIn](https://www.linkedin.com/in/serggios9/) · [GitHub](https://github.com/Serggios9)