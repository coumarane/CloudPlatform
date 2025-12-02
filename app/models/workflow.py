from datetime import datetime

from app.models import db


class Workflow(db.Model):
    __tablename__ = "workflow"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), index=True, unique=True)
    description = db.Column(db.String(256))
    steps = db.relationship("Step", backref="workflow", lazy="dynamic")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self) -> str:
        return f"<Workflow {self.name}>"

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }


class Step(db.Model):
    __tablename__ = "step"

    id = db.Column(db.Integer, primary_key=True)
    workflow_id = db.Column(db.Integer, db.ForeignKey("workflow.id"))
    name = db.Column(db.String(64))
    type = db.Column(db.String(64))
    config = db.Column(db.JSON)
    order = db.Column(db.Integer)

    def __repr__(self) -> str:
        return f"<Step {self.name}>"

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "workflow_id": self.workflow_id,
            "name": self.name,
            "type": self.type,
            "config": self.config,
            "order": self.order,
        }
