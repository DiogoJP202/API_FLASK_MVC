from app.extensions import db

class Professor(db.Model):
    __tablename__ = "professores"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    idade = db.Column(db.Integer, nullable=True)
    materia = db.Column(db.String(100), nullable=True)
    observacoes = db.Column(db.Text, nullable=True)

    # relacionamento 1:N com Turma
    turmas = db.relationship("Turma", back_populates="professor", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "idade": self.idade,
            "materia": self.materia,
            "observacoes": self.observacoes,
        }
