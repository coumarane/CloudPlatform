"""Seed initial data for development."""
from __future__ import annotations

import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from app import create_app  # noqa: E402
from app.models import Connector, Environment, Run, Workflow, User, db  # noqa: E402


def seed():
    app = create_app()
    with app.app_context():
        db.drop_all()
        db.create_all()

        # Users
        users = [
            ("admin@example.com", "Admin User", "password123"),
            ("ops@example.com", "Ops User", "password123"),
            ("viewer@example.com", "Viewer User", "password123"),
        ]
        user_objs = []
        for email, name, pwd in users:
            u = User(email=email, name=name, provider="local")
            u.set_password(pwd)
            user_objs.append(u)

        # Connectors
        connectors = [
            Connector(name="aws-primary", type="AWS", config={"region": "us-east-1"}),
            Connector(name="aws-dr", type="AWS", config={"region": "us-west-2"}),
            Connector(name="azure-core", type="Azure", config={"region": "eastus"}),
            Connector(name="gcp-analytics", type="GCP", config={"region": "us-central1"}),
        ]

        # Workflows
        workflows = [
            Workflow(name="daily-backup", description="Back up critical data"),
            Workflow(name="deploy-api", description="Deploy API service"),
            Workflow(name="nightly-report", description="Generate nightly analytics report"),
        ]

        # Environments
        envs = [
            Environment(name="dev", status="Active", version="1.1"),
            Environment(name="staging", status="Active", version="1.1"),
            Environment(name="prod", status="Active", version="1.0"),
        ]

        db.session.add_all(user_objs + connectors + workflows + envs)
        db.session.commit()

        # Runs
        runs = [
            Run(
                workflow_id=workflows[0].id,
                status="Success",
                triggered_by="admin@example.com",
                environment="dev",
                duration="2m",
            ),
            Run(
                workflow_id=workflows[1].id,
                status="Running",
                triggered_by="ops@example.com",
                environment="staging",
                duration="3m 10s",
            ),
            Run(
                workflow_id=workflows[2].id,
                status="Failed",
                triggered_by="automated",
                environment="prod",
                duration="45s",
            ),
        ]
        db.session.add_all(runs)
        db.session.commit()
        print("Seed data inserted.")


if __name__ == "__main__":
    seed()
