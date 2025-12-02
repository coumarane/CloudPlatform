"""Initial migration

Revision ID: 0a2225365b4e
Revises: 
Create Date: 2025-12-02 11:33:06.109950
"""
from __future__ import annotations

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "0a2225365b4e"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "connector",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(length=64), index=True, unique=True),
        sa.Column("type", sa.String(length=64)),
        sa.Column("config", sa.JSON()),
        sa.Column("created_at", sa.DateTime()),
    )

    op.create_table(
        "workflow",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(length=64), index=True, unique=True),
        sa.Column("description", sa.String(length=256)),
        sa.Column("created_at", sa.DateTime()),
    )

    op.create_table(
        "step",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("workflow_id", sa.Integer(), sa.ForeignKey("workflow.id")),
        sa.Column("name", sa.String(length=64)),
        sa.Column("type", sa.String(length=64)),
        sa.Column("config", sa.JSON()),
        sa.Column("order", sa.Integer()),
    )

    op.create_table(
        "run",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("workflow_id", sa.Integer(), sa.ForeignKey("workflow.id")),
        sa.Column("status", sa.String(length=32)),
        sa.Column("logs", sa.Text()),
        sa.Column("started_at", sa.DateTime()),
        sa.Column("finished_at", sa.DateTime()),
    )


def downgrade() -> None:
    op.drop_table("run")
    op.drop_table("step")
    op.drop_table("workflow")
    op.drop_table("connector")
