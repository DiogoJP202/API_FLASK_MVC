from flask import Blueprint

def register_controllers(app):
    # vamos importar aqui pra não dar import circular
    from .professor_controller import professor_bp
    from .turma_controller import turma_bp
    from .aluno_controller import aluno_bp

    app.register_blueprint(professor_bp, url_prefix="/api/professores")
    app.register_blueprint(turma_bp, url_prefix="/api/turmas")
    app.register_blueprint(aluno_bp, url_prefix="/api/alunos")
