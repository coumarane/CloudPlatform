import os

from dotenv import load_dotenv
from flask import Flask
from flask_migrate import Migrate

from config import Config
from models import db
from routes import main

load_dotenv()


print("DATABASE_URL: {}".format(os.environ.get("DATABASE_URL")))


def create_app(config_class: type[Config] = Config) -> Flask:
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    Migrate(app, db)

    app.register_blueprint(main)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
