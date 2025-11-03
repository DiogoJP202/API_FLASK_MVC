from typing import List, Optional

from app.extensions import db
from app.models import Aluno


def list_alunos() -> List[Aluno]:
    return Aluno.query.all()


def get_aluno(aluno_id: int) -> Optional[Aluno]:
    return Aluno.query.get(aluno_id)


def save_aluno(aluno: Aluno) -> Aluno:
    db.session.add(aluno)
    db.session.commit()
    return aluno


def delete_aluno(aluno: Aluno) -> None:
    db.session.delete(aluno)
    db.session.commit()

