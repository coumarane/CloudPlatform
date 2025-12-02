"""Add status and last_validated to Connector model

Revision ID: face5db9d435
Revises: 9233fc0f436f
Create Date: 2025-12-02 12:28:24.678087
"""
from __future__ import annotations

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "face5db9d435"
down_revision = "9233fc0f436f"
branch_labels = None
depends_on = None


def upgrade() -> None:
    with op.batch_alter_table("connector", schema=None) as batch_op:
        batch_op.add_column(sa.Column("status", sa.String(length=32), nullable=True))
        batch_op.add_column(sa.Column("last_validated", sa.DateTime(), nullable=True))


def downgrade() -> None:
    with op.batch_alter_table("connector", schema=None) as batch_op:
        batch_op.drop_column("last_validated")
        batch_op.drop_column("status")
