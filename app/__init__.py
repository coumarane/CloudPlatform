"""
Flask Application Factory
"""
import os

from flask import Flask
from flask_migrate import Migrate

from config import config

from flask_login import LoginManager

def create_app(config_name: str | None = None) -> Flask:
    if config_name is None:
        config_name = os.environ.get("FLASK_ENV", "development")

    app = Flask(__name__)
    app.config.from_object(config[config_name])
    config[config_name].init_app(app)

    from app.models import db, User

    db.init_app(app)
    migrate = Migrate(app, db)

    # Login setup
    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    from app.api import register_api_blueprints
    from app.web import register_web_blueprints
    from app.auth import auth_bp

    register_api_blueprints(app)
    register_web_blueprints(app)
    app.register_blueprint(auth_bp)

    with app.app_context():
        db.create_all()

    return app
