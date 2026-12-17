from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class Prioridade(Enum):
    """Opções permitidas para a prioridade de uma tarefa."""
    BAIXA = "BAIXA"
    MEDIA = "MEDIA"
    ALTA = "ALTA"


class Status(Enum):
    """Opções permitidas para o status de uma tarefa."""
    A_FAZER = "A_FAZER"
    EM_PROGRESSO = "EM_PROGRESSO"
    CONCLUIDO = "CONCLUIDO"


@dataclass
class Tarefa:
    """Representa uma tarefa do sistema (a 'ficha' preenchida)."""
    id: int
    titulo: str
    descricao: str
    prioridade: Prioridade
    status: Status
    data_criacao: datetime
