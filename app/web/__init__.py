"""Web blueprints initialization"""
from app.web.main import web_bp


def register_web_blueprints(app):
    app.register_blueprint(web_bp)
