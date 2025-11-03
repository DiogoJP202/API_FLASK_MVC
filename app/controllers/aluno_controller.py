from flask import Blueprint, jsonify, request
from flasgger import swag_from
from app.extensions import db
from app.models.aluno import Aluno
from app.models.turma import Turma

aluno_bp = Blueprint("alunos", __name__)

# CREATE - POST /api/alunos
@aluno_bp.route("/", methods=["POST"])
@swag_from({
    "tags": ["Alunos"],
    "summary": "Cria um novo aluno",
    "description": "Cria um aluno associado a uma turma existente.",
    "requestBody": {
        "required": True,
        "content": {
            "application/json": {
                "example": {
                    "nome": "João da Silva",
                    "idade": 15,
                    "turma_id": 1,
                    "data_nascimento": "2010-05-14",
                    "nota_primeiro_semestre": 8.0,
                    "nota_segundo_semestre": 7.5
                }
            }
        }
    },
    "responses": {
        201: {
            "description": "Aluno criado com sucesso",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "nome": "João da Silva",
                        "idade": 15,
                        "turma_id": 1,
                        "media_final": 7.75
                    }
                }
            }
        },
        400: {"description": "Campos obrigatórios ausentes"},
        404: {"description": "Turma não encontrada"}
    }
})
def create_aluno():
    data = request.get_json()

    if not data or "nome" not in data or "turma_id" not in data:
        return jsonify({"error": "Campos 'nome' e 'turma_id' são obrigatórios"}), 400

    turma = Turma.query.get(data["turma_id"])
    if not turma:
        return jsonify({"error": "Turma não encontrada"}), 404

    aluno = Aluno(
        nome=data["nome"],
        idade=data.get("idade"),
        turma_id=data["turma_id"],
        data_nascimento=data.get("data_nascimento"),
        nota_primeiro_semestre=data.get("nota_primeiro_semestre"),
        nota_segundo_semestre=data.get("nota_segundo_semestre"),
    )

    if aluno.nota_primeiro_semestre is not None and aluno.nota_segundo_semestre is not None:
        aluno.media_final = round((aluno.nota_primeiro_semestre + aluno.nota_segundo_semestre) / 2, 2)

    db.session.add(aluno)
    db.session.commit()
    return jsonify(aluno.to_dict()), 201


# READ ALL - GET /api/alunos
@aluno_bp.route("/", methods=["GET"])
@swag_from({
    "tags": ["Alunos"],
    "summary": "Lista todos os alunos",
    "responses": {
        200: {
            "description": "Lista de alunos retornada com sucesso",
            "content": {
                "application/json": {
                    "example": [
                        {"id": 1, "nome": "João", "turma_id": 1},
                        {"id": 2, "nome": "Maria", "turma_id": 2}
                    ]
                }
            }
        }
    }
})
def list_alunos():
    alunos = Aluno.query.all()
    return jsonify([a.to_dict() for a in alunos]), 200


# READ ONE - GET /api/alunos/<id>
@aluno_bp.route("/<int:id_aluno>", methods=["GET"])
@swag_from({
    "tags": ["Alunos"],
    "summary": "Busca um aluno pelo ID",
    "parameters": [
        {"name": "id_aluno", "in": "path", "required": True, "schema": {"type": "integer"}}
    ],
    "responses": {
        200: {"description": "Aluno encontrado"},
        404: {"description": "Aluno não encontrado"}
    }
})
def get_aluno(id_aluno):
    aluno = Aluno.query.get(id_aluno)
    if not aluno:
        return jsonify({"error": "Aluno não encontrado"}), 404
    return jsonify(aluno.to_dict()), 200


# UPDATE - PUT /api/alunos/<id>
@aluno_bp.route("/<int:id_aluno>", methods=["PUT"])
@swag_from({
    "tags": ["Alunos"],
    "summary": "Atualiza dados de um aluno existente",
    "parameters": [
        {"name": "id_aluno", "in": "path", "required": True, "schema": {"type": "integer"}}
    ],
    "requestBody": {
        "required": True,
        "content": {
            "application/json": {
                "example": {
                    "nome": "Maria Clara",
                    "idade": 16,
                    "nota_primeiro_semestre": 9.0,
                    "nota_segundo_semestre": 8.5,
                    "turma_id": 2
                }
            }
        }
    },
    "responses": {
        200: {"description": "Aluno atualizado com sucesso"},
        404: {"description": "Aluno ou turma não encontrada"}
    }
})
def update_aluno(id_aluno):
    aluno = Aluno.query.get(id_aluno)
    if not aluno:
        return jsonify({"error": "Aluno não encontrado"}), 404

    data = request.get_json()
    aluno.nome = data.get("nome", aluno.nome)
    aluno.idade = data.get("idade", aluno.idade)
    aluno.data_nascimento = data.get("data_nascimento", aluno.data_nascimento)

    if "nota_primeiro_semestre" in data:
        aluno.nota_primeiro_semestre = data["nota_primeiro_semestre"]
    if "nota_segundo_semestre" in data:
        aluno.nota_segundo_semestre = data["nota_segundo_semestre"]

    if aluno.nota_primeiro_semestre is not None and aluno.nota_segundo_semestre is not None:
        aluno.media_final = round((aluno.nota_primeiro_semestre + aluno.nota_segundo_semestre) / 2, 2)

    if "turma_id" in data:
        turma = Turma.query.get(data["turma_id"])
        if not turma:
            return jsonify({"error": "Turma não encontrada"}), 404
        aluno.turma_id = data["turma_id"]

    db.session.commit()
    return jsonify(aluno.to_dict()), 200


# DELETE - DELETE /api/alunos/<id>
@aluno_bp.route("/<int:id_aluno>", methods=["DELETE"])
@swag_from({
    "tags": ["Alunos"],
    "summary": "Remove um aluno pelo ID",
    "parameters": [
        {"name": "id_aluno", "in": "path", "required": True, "schema": {"type": "integer"}}
    ],
    "responses": {
        200: {"description": "Aluno removido com sucesso"},
        404: {"description": "Aluno não encontrado"}
    }
})
def delete_aluno(id_aluno):
    aluno = Aluno.query.get(id_aluno)
    if not aluno:
        return jsonify({"error": "Aluno não encontrado"}), 404

    db.session.delete(aluno)
    db.session.commit()
    return jsonify({"message": "Aluno removido com sucesso"}), 200
