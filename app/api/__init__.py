"""API blueprints initialization"""
from flask import Blueprint

from app.api.connectors import api_bp as connectors_bp
from app.api.workflows import api_bp as workflows_bp


def register_api_blueprints(app):
    app.register_blueprint(connectors_bp)
    app.register_blueprint(workflows_bp)
