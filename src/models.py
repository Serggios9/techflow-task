from dataclasses import dataclass
from datetime import date, datetime
from enum import Enum
from typing import Optional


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

    prazo: Optional[date] = None

    @property
    def atrasada(self):
        """Está atrasada se o prazo já passou e a tarefa não foi concluída."""
        return (
            self.prazo is not None
            and self.prazo < date.today()
            and self.status != Status.CONCLUIDO
        )
