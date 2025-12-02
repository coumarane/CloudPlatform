"""Utility to refresh connector validation timestamp."""
from __future__ import annotations

from datetime import datetime

from app import create_app
from app.models import Connector, db


def refresh_status(new_status: str = "Active") -> None:
    app = create_app()
    with app.app_context():
        connectors = Connector.query.all()
        for c in connectors:
            c.status = new_status
            c.last_validated = datetime.utcnow()
        db.session.commit()
        print(f"Updated {len(connectors)} connector(s) to status '{new_status}'.")


if __name__ == "__main__":
    refresh_status()
