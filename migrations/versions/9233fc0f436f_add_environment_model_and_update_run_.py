"""Add environment model and update run model

Revision ID: 9233fc0f436f
Revises: 0a2225365b4e
Create Date: 2025-12-02 12:08:00.648785
"""
from __future__ import annotations

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "9233fc0f436f"
down_revision = "0a2225365b4e"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "environment",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(length=64), nullable=False),
        sa.Column("status", sa.String(length=32), nullable=True),
        sa.Column("version", sa.String(length=32), nullable=True),
        sa.Column("description", sa.String(length=256), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("name"),
    )

    with op.batch_alter_table("run", schema=None) as batch_op:
        batch_op.add_column(sa.Column("triggered_by", sa.String(length=64), nullable=True))
        batch_op.add_column(sa.Column("environment", sa.String(length=32), nullable=True))
        batch_op.add_column(sa.Column("duration", sa.String(length=32), nullable=True))


def downgrade() -> None:
    with op.batch_alter_table("run", schema=None) as batch_op:
        batch_op.drop_column("duration")
        batch_op.drop_column("environment")
        batch_op.drop_column("triggered_by")

    op.drop_table("environment")
