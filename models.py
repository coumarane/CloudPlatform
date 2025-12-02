from datetime import datetime

from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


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


class Workflow(db.Model):
    __tablename__ = "workflow"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), index=True, unique=True)
    description = db.Column(db.String(256))
    steps = db.relationship("Step", backref="workflow", lazy="dynamic")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self) -> str:
        return f"<Workflow {self.name}>"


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


class Environment(db.Model):
    __tablename__ = "environment"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), unique=True)
    status = db.Column(db.String(32))
    version = db.Column(db.String(32))
    description = db.Column(db.String(256))
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self) -> str:
        return f"<Environment {self.name}>"
