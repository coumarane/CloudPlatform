from datetime import datetime

from app.models import db


class Environment(db.Model):
    __tablename__ = "environment"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), unique=True)
    status = db.Column(db.String(32))
    version = db.Column(db.String(32))
    description = db.Column(db.String(256))
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)

    variables = db.relationship(
        "EnvironmentVariable",
        backref="environment",
        lazy="dynamic",
        cascade="all, delete-orphan",
    )
    secrets = db.relationship(
        "Secret",
        backref="environment",
        lazy="dynamic",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return f"<Environment {self.name}>"

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "status": self.status,
            "version": self.version,
            "description": self.description,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }
