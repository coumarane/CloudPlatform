from datetime import datetime

from app.models import db


class Run(db.Model):
    __tablename__ = "run"

    id = db.Column(db.Integer, primary_key=True)
    workflow_id = db.Column(db.Integer, db.ForeignKey("workflow.id"))
    status = db.Column(db.String(32))
    logs = db.Column(db.Text)
    triggered_by = db.Column(db.String(64))
    environment = db.Column(db.String(32))
    duration = db.Column(db.String(32))
    started_at = db.Column(db.DateTime, default=datetime.utcnow)
    finished_at = db.Column(db.DateTime)

    workflow = db.relationship("Workflow", backref="runs")

    def __repr__(self) -> str:
        return f"<Run {self.id}>"

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "workflow_id": self.workflow_id,
            "status": self.status,
            "triggered_by": self.triggered_by,
            "environment": self.environment,
            "duration": self.duration,
            "started_at": self.started_at.isoformat() if self.started_at else None,
            "finished_at": self.finished_at.isoformat() if self.finished_at else None,
        }
