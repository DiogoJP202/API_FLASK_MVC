from flask import Blueprint, jsonify, request
from flasgger import swag_from
from app.extensions import db
from app.models.professor import Professor

professor_bp = Blueprint("professores", __name__)

# CREATE - POST /api/professores
@professor_bp.route("/", methods=["POST"])
@swag_from({
    "tags": ["Professores"],
    "summary": "Cria um novo professor",
    "description": "Cria um registro de professor com nome obrigatório e campos opcionais de idade, matéria e observações.",
    "requestBody": {
        "required": True,
        "content": {
            "application/json": {
                "example": {
                    "nome": "Marcos Paulo",
                    "idade": 42,
                    "materia": "Matemática",
                    "observacoes": "Gosta de geometria espacial"
                }
            }
        }
    },
    "responses": {
        201: {
            "description": "Professor criado com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "nome": "Marcos Paulo",
                        "idade": 42,
                        "materia": "Matemática",
                        "observacoes": "Gosta de geometria espacial"
                    }
                }
            }
        },
        400: {"description": "Campo 'nome' é obrigatório"}
    }
})
def create_professor():
    data = request.get_json()
    if not data or "nome" not in data:
        return jsonify({"error": "Campo 'nome' é obrigatório"}), 400

    professor = Professor(
        nome=data["nome"],
        idade=data.get("idade"),
        materia=data.get("materia"),
        observacoes=data.get("observacoes"),
    )

    db.session.add(professor)
    db.session.commit()

    return jsonify(professor.to_dict()), 201


# READ ALL - GET /api/professores
@professor_bp.route("/", methods=["GET"])
@swag_from({
    "tags": ["Professores"],
    "summary": "Lista todos os professores",
    "description": "Retorna todos os professores cadastrados no sistema.",
    "responses": {
        200: {
            "description": "Lista de professores retornada com sucesso",
            "content": {
                "application/json": {
                    "example": [
                        {"id": 1, "nome": "Marcos Paulo", "materia": "Matemática"},
                        {"id": 2, "nome": "Ana Souza", "materia": "História"}
                    ]
                }
            }
        }
    }
})
def list_professores():
    professores = Professor.query.all()
    return jsonify([p.to_dict() for p in professores]), 200


# READ ONE - GET /api/professores/<id>
@professor_bp.route("/<int:id_professor>", methods=["GET"])
@swag_from({
    "tags": ["Professores"],
    "summary": "Busca um professor pelo ID",
    "parameters": [
        {"name": "id_professor", "in": "path", "required": True, "schema": {"type": "integer"}}
    ],
    "responses": {
        200: {
            "description": "Professor encontrado",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "nome": "Marcos Paulo",
                        "idade": 42,
                        "materia": "Matemática",
                        "observacoes": "Gosta de geometria espacial"
                    }
                }
            }
        },
        404: {"description": "Professor não encontrado"}
    }
})
def get_professor(id_professor):
    professor = Professor.query.get(id_professor)
    if not professor:
        return jsonify({"error": "Professor não encontrado"}), 404
    return jsonify(professor.to_dict()), 200


# UPDATE - PUT /api/professores/<id>
@professor_bp.route("/<int:id_professor>", methods=["PUT"])
@swag_from({
    "tags": ["Professores"],
    "summary": "Atualiza dados de um professor existente",
    "parameters": [
        {"name": "id_professor", "in": "path", "required": True, "schema": {"type": "integer"}}
    ],
    "requestBody": {
        "required": True,
        "content": {
            "application/json": {
                "example": {
                    "nome": "Marcos P. Silva",
                    "idade": 43,
                    "materia": "Matemática Avançada",
                    "observacoes": "Atualmente coordenador pedagógico"
                }
            }
        }
    },
    "responses": {
        200: {
            "description": "Professor atualizado com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "nome": "Marcos P. Silva",
                        "idade": 43,
                        "materia": "Matemática Avançada",
                        "observacoes": "Atualmente coordenador pedagógico"
                    }
                }
            }
        },
        404: {"description": "Professor não encontrado"}
    }
})
def update_professor(id_professor):
    professor = Professor.query.get(id_professor)
    if not professor:
        return jsonify({"error": "Professor não encontrado"}), 404

    data = request.get_json()
    professor.nome = data.get("nome", professor.nome)
    professor.idade = data.get("idade", professor.idade)
    professor.materia = data.get("materia", professor.materia)
    professor.observacoes = data.get("observacoes", professor.observacoes)

    db.session.commit()
    return jsonify(professor.to_dict()), 200


# DELETE - DELETE /api/professores/<id>
@professor_bp.route("/<int:id_professor>", methods=["DELETE"])
@swag_from({
    "tags": ["Professores"],
    "summary": "Remove um professor pelo ID",
    "parameters": [
        {"name": "id_professor", "in": "path", "required": True, "schema": {"type": "integer"}}
    ],
    "responses": {
        200: {
            "description": "Professor removido com sucesso",
            "content": {
                "application/json": {
                    "example": {"message": "Professor removido com sucesso"}
                }
            }
        },
        404: {"description": "Professor não encontrado"}
    }
})
def delete_professor(id_professor):
    professor = Professor.query.get(id_professor)
    if not professor:
        return jsonify({"error": "Professor não encontrado"}), 404

    db.session.delete(professor)
    db.session.commit()
    return jsonify({"message": "Professor removido com sucesso"}), 200
