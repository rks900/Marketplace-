"""initial schema

Revision ID: 0001
Revises:
Create Date: 2026-04-20

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "organization",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sqlmodel.sql.sqltypes.AutoString, nullable=False),
        sa.Column("slug", sqlmodel.sql.sqltypes.AutoString, nullable=False, unique=True),
        sa.Column("stripe_customer_id", sqlmodel.sql.sqltypes.AutoString, nullable=True),
        sa.Column("plan", sqlmodel.sql.sqltypes.AutoString, nullable=False, server_default="free"),
        sa.Column("trial_ends_at", sa.DateTime, nullable=True),
        sa.Column("created_at", sa.DateTime, server_default=sa.func.now()),
    )
    op.create_table(
        "user",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("email", sqlmodel.sql.sqltypes.AutoString, nullable=False, unique=True, index=True),
        sa.Column("hashed_password", sqlmodel.sql.sqltypes.AutoString, nullable=True),
        sa.Column("full_name", sqlmodel.sql.sqltypes.AutoString, nullable=True),
        sa.Column("role", sqlmodel.sql.sqltypes.AutoString, nullable=False, server_default="member"),
        sa.Column("organization_id", sa.Integer, sa.ForeignKey("organization.id"), nullable=True),
        sa.Column("is_active", sa.Boolean, nullable=False, server_default=sa.true()),
        sa.Column("is_verified", sa.Boolean, nullable=False, server_default=sa.false()),
        sa.Column("referral_code", sqlmodel.sql.sqltypes.AutoString, nullable=True, unique=True),
        sa.Column("referred_by_id", sa.Integer, sa.ForeignKey("user.id"), nullable=True),
        sa.Column("created_at", sa.DateTime, server_default=sa.func.now()),
    )
    op.create_table(
        "subscription",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("organization_id", sa.Integer, sa.ForeignKey("organization.id"), nullable=False),
        sa.Column("stripe_subscription_id", sqlmodel.sql.sqltypes.AutoString, nullable=True),
        sa.Column("status", sqlmodel.sql.sqltypes.AutoString, nullable=False, server_default="trialing"),
        sa.Column("plan", sqlmodel.sql.sqltypes.AutoString, nullable=False),
        sa.Column("current_period_end", sa.DateTime, nullable=True),
        sa.Column("cancel_at_period_end", sa.Boolean, nullable=False, server_default=sa.false()),
        sa.Column("created_at", sa.DateTime, server_default=sa.func.now()),
    )
    op.create_table(
        "usage_event",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("organization_id", sa.Integer, sa.ForeignKey("organization.id"), nullable=False, index=True),
        sa.Column("user_id", sa.Integer, sa.ForeignKey("user.id"), nullable=True),
        sa.Column("kind", sqlmodel.sql.sqltypes.AutoString, nullable=False),
        sa.Column("quantity", sa.Float, nullable=False, server_default="1"),
        sa.Column("metadata_json", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime, server_default=sa.func.now(), index=True),
    )
    op.create_table(
        "note",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("organization_id", sa.Integer, sa.ForeignKey("organization.id"), nullable=False, index=True),
        sa.Column("user_id", sa.Integer, sa.ForeignKey("user.id"), nullable=False),
        sa.Column("patient_ref", sqlmodel.sql.sqltypes.AutoString, nullable=True),
        sa.Column("transcript", sa.Text, nullable=False),
        sa.Column("soap_subjective", sa.Text, nullable=True),
        sa.Column("soap_objective", sa.Text, nullable=True),
        sa.Column("soap_assessment", sa.Text, nullable=True),
        sa.Column("soap_plan", sa.Text, nullable=True),
        sa.Column("status", sqlmodel.sql.sqltypes.AutoString, nullable=False, server_default="pending"),
        sa.Column("duration_seconds", sa.Float, nullable=True),
        sa.Column("created_at", sa.DateTime, server_default=sa.func.now(), index=True),
    )
    op.create_table(
        "email_log",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("user_id", sa.Integer, sa.ForeignKey("user.id"), nullable=True),
        sa.Column("template", sqlmodel.sql.sqltypes.AutoString, nullable=False),
        sa.Column("status", sqlmodel.sql.sqltypes.AutoString, nullable=False),
        sa.Column("created_at", sa.DateTime, server_default=sa.func.now()),
    )


def downgrade() -> None:
    for t in ["email_log", "note", "usage_event", "subscription", "user", "organization"]:
        op.drop_table(t)
