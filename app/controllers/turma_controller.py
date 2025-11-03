from flask import Blueprint, jsonify, request
from flasgger import swag_from
from app.extensions import db
from app.models.turma import Turma
from app.models.professor import Professor

turma_bp = Blueprint("turmas", __name__)

# CREATE - POST /api/turmas
@turma_bp.route("/", methods=["POST"])
@swag_from({
    "tags": ["Turmas"],
    "summary": "Cria uma nova turma",
    "description": "Cria uma turma associada a um professor existente. Campos 'descricao' e 'professor_id' são obrigatórios.",
    "requestBody": {
        "required": True,
        "content": {
            "application/json": {
                "example": {
                    "descricao": "Turma 1A - Ensino Médio",
                    "professor_id": 1,
                    "ativo": True
                }
            }
        }
    },
    "responses": {
        201: {
            "description": "Turma criada com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "descricao": "Turma 1A - Ensino Médio",
                        "professor_id": 1,
                        "ativo": True
                    }
                }
            }
        },
        400: {"description": "Campos obrigatórios ausentes"},
        404: {"description": "Professor não encontrado"}
    }
})
def create_turma():
    data = request.get_json()

    if not data or "descricao" not in data or "professor_id" not in data:
        return jsonify({"error": "Campos 'descricao' e 'professor_id' são obrigatórios"}), 400

    professor = Professor.query.get(data["professor_id"])
    if not professor:
        return jsonify({"error": "Professor não encontrado"}), 404

    turma = Turma(
        descricao=data["descricao"],
        professor_id=data["professor_id"],
        ativo=data.get("ativo", True),
    )

    db.session.add(turma)
    db.session.commit()
    return jsonify(turma.to_dict()), 201


# READ ALL - GET /api/turmas
@turma_bp.route("/", methods=["GET"])
@swag_from({
    "tags": ["Turmas"],
    "summary": "Lista todas as turmas",
    "description": "Retorna todas as turmas cadastradas, com suas informações básicas e professor associado.",
    "responses": {
        200: {
            "description": "Lista de turmas retornada com sucesso",
            "content": {
                "application/json": {
                    "example": [
                        {"id": 1, "descricao": "Turma 1A", "professor_id": 1, "ativo": True},
                        {"id": 2, "descricao": "Turma 2B", "professor_id": 3, "ativo": False}
                    ]
                }
            }
        }
    }
})
def list_turmas():
    turmas = Turma.query.all()
    return jsonify([t.to_dict() for t in turmas]), 200


# READ ONE - GET /api/turmas/<id>
@turma_bp.route("/<int:id_turma>", methods=["GET"])
@swag_from({
    "tags": ["Turmas"],
    "summary": "Busca uma turma pelo ID",
    "parameters": [
        {"name": "id_turma", "in": "path", "required": True, "schema": {"type": "integer"}}
    ],
    "responses": {
        200: {
            "description": "Turma encontrada",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "descricao": "Turma 1A - Ensino Médio",
                        "professor_id": 1,
                        "ativo": True
                    }
                }
            }
        },
        404: {"description": "Turma não encontrada"}
    }
})
def get_turma(id_turma):
    turma = Turma.query.get(id_turma)
    if not turma:
        return jsonify({"error": "Turma não encontrada"}), 404
    return jsonify(turma.to_dict()), 200


# UPDATE - PUT /api/turmas/<id>
@turma_bp.route("/<int:id_turma>", methods=["PUT"])
@swag_from({
    "tags": ["Turmas"],
    "summary": "Atualiza uma turma existente",
    "parameters": [
        {"name": "id_turma", "in": "path", "required": True, "schema": {"type": "integer"}}
    ],
    "requestBody": {
        "required": True,
        "content": {
            "application/json": {
                "example": {
                    "descricao": "Turma 1B - Ensino Médio",
                    "professor_id": 2,
                    "ativo": False
                }
            }
        }
    },
    "responses": {
        200: {
            "description": "Turma atualizada com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "descricao": "Turma 1B - Ensino Médio",
                        "professor_id": 2,
                        "ativo": False
                    }
                }
            }
        },
        404: {"description": "Turma ou professor não encontrado"}
    }
})
def update_turma(id_turma):
    turma = Turma.query.get(id_turma)
    if not turma:
        return jsonify({"error": "Turma não encontrada"}), 404

    data = request.get_json()

    if "professor_id" in data:
        professor = Professor.query.get(data["professor_id"])
        if not professor:
            return jsonify({"error": "Professor não encontrado"}), 404
        turma.professor_id = data["professor_id"]

    turma.descricao = data.get("descricao", turma.descricao)
    turma.ativo = data.get("ativo", turma.ativo)

    db.session.commit()
    return jsonify(turma.to_dict()), 200


# DELETE - DELETE /api/turmas/<id>
@turma_bp.route("/<int:id_turma>", methods=["DELETE"])
@swag_from({
    "tags": ["Turmas"],
    "summary": "Remove uma turma pelo ID",
    "parameters": [
        {"name": "id_turma", "in": "path", "required": True, "schema": {"type": "integer"}}
    ],
    "responses": {
        200: {
            "description": "Turma removida com sucesso",
            "content": {
                "application/json": {
                    "example": {"message": "Turma removida com sucesso"}
                }
            }
        },
        404: {"description": "Turma não encontrada"}
    }
})
def delete_turma(id_turma):
    turma = Turma.query.get(id_turma)
    if not turma:
        return jsonify({"error": "Turma não encontrada"}), 404

    db.session.delete(turma)
    db.session.commit()
    return jsonify({"message": "Turma removida com sucesso"}), 200
