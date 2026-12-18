# TechFlow Task

## Objetivo
Sistema web de gerenciamento de tarefas para uma startup de logística
(cliente fictício da TechFlow Solutions). Projeto acadêmico de Engenharia de Software para a faculdade UNIFECAF.

## Escopo inicial
- Criar, listar, editar e excluir tarefas
- Definir prioridade (baixa, média, alta)
- Atualizar status (a fazer, em progresso, concluído)
- Painel com a quantidade de tarefas por status

## Mudança de escopo

**Data:** (escreva a data de hoje)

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

## Metodologia
Kanban, com quadro no GitHub Projects.

## Tecnologias
Python, Flask, SQLite, HTML/CSS, Pytest e GitHub Actions.
