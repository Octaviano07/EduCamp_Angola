from flask import Flask
from app.extensions import db,login_manager
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    from app import models  # noqa: F401

    from app.public.routes import public_bp
    from app.institutions.routes import institutions_bp
    from app.courses.routes import courses_bp
    from app.suggestions.routes import suggestions_bp
    from app.admin.routes import admin_bp

    app.register_blueprint(public_bp)
    app.register_blueprint(institutions_bp, url_prefix='/instituicoes')
    app.register_blueprint(courses_bp, url_prefix='/cursos')
    app.register_blueprint(suggestions_bp, url_prefix='/sugestoes')
    app.register_blueprint(admin_bp, url_prefix='/admin')

    return app