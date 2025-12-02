from datetime import datetime

from app.models import db


class EnvironmentVariable(db.Model):
    __tablename__ = "environment_variable"

    id = db.Column(db.Integer, primary_key=True)
    environment_id = db.Column(
        db.Integer,
        db.ForeignKey("environment.id"),
        nullable=False,
        index=True,
    )
    key = db.Column(db.String(128), nullable=False)
    value = db.Column(db.String(512), nullable=False)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    __table_args__ = (db.UniqueConstraint("environment_id", "key", name="uix_env_key"),)

    def __repr__(self) -> str:
        return f"<EnvironmentVariable {self.key}>"


class Secret(db.Model):
    __tablename__ = "secret"

    id = db.Column(db.Integer, primary_key=True)
    environment_id = db.Column(
        db.Integer,
        db.ForeignKey("environment.id"),
        nullable=False,
        index=True,
    )
    name = db.Column(db.String(128), nullable=False)
    value = db.Column(db.String(512), nullable=False)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    __table_args__ = (
        db.UniqueConstraint("environment_id", "name", name="uix_env_secret_name"),
    )

    def __repr__(self) -> str:
        return f"<Secret {self.name}>"
