"""
Generic single-database configuration.
"""
from __future__ import annotations

from alembic import op
import sqlalchemy as sa
import typing as t

target_metadata = None

def upgrade() -> None:
    pass

def downgrade() -> None:
    pass
