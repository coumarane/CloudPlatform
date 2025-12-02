from datetime import datetime

from app.models import db


class Connector(db.Model):
    __tablename__ = "connector"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), index=True, unique=True)
    type = db.Column(db.String(64))
    config = db.Column(db.JSON)
    status = db.Column(db.String(32), default="Active")
    last_validated = db.Column(db.DateTime, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self) -> str:
        return f"<Connector {self.name}>"

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "type": self.type,
            "status": self.status,
            "last_validated": self.last_validated.isoformat()
            if self.last_validated
            else None,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }
