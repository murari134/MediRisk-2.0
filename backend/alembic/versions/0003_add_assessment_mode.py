"""Add assessment_mode to health_assessments."""

from alembic import op
import sqlalchemy as sa

revision = "0003_add_assessment_mode"
down_revision = "0002_add_refresh_tokens"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "health_assessments",
        sa.Column(
            "assessment_mode",
            sa.String(length=32),
            nullable=False,
            server_default="individual",
        ),
    )


def downgrade() -> None:
    op.drop_column("health_assessments", "assessment_mode")
