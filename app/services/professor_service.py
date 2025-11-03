from typing import List, Optional

from app.extensions import db
from app.models import Professor


def list_professores() -> List[Professor]:
    return Professor.query.all()


def get_professor(professor_id: int) -> Optional[Professor]:
    return Professor.query.get(professor_id)


def save_professor(professor: Professor) -> Professor:
    db.session.add(professor)
    db.session.commit()
    return professor


def delete_professor(professor: Professor) -> None:
    db.session.delete(professor)
    db.session.commit()

