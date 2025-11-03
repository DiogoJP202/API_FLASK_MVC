from flask import Flask
from flasgger import Swagger
from .config import Config
from .extensions import db, migrate
from .controllers import register_controllers

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Inicializa as extensões
    db.init_app(app)
    migrate.init_app(app, db)

    # Swagger (documentação automática)
    Swagger(app, template={
        "swagger": "2.0",
        "info": {
            "title": "Flask School API",
            "description": "API para gerenciamento de Professores, Turmas e Alunos.",
            "version": "1.0.0",
            "contact": {
                "responsibleOrganization": "Impacta University",
                "responsibleDeveloper": "Diogo Antonny",
                "email": "diogo.antonny@exemplo.com",
            },
        },
        "basePath": "/api",
        "schemes": ["http"],
    })

    # Registra os blueprints
    register_controllers(app)

    return app
