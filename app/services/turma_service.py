from typing import List, Optional

from app.extensions import db
from app.models import Turma


def list_turmas() -> List[Turma]:
    return Turma.query.all()


def get_turma(turma_id: int) -> Optional[Turma]:
    return Turma.query.get(turma_id)


def save_turma(turma: Turma) -> Turma:
    db.session.add(turma)
    db.session.commit()
    return turma


def delete_turma(turma: Turma) -> None:
    db.session.delete(turma)
    db.session.commit()

