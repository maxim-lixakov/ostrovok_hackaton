"""Update criteria models with comprehensive evaluation fields

Revision ID: 20251001_0003
Revises: 20251001_0002
Create Date: 2025-10-01 12:00:00.000000

"""

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "20251001_0003"
down_revision = "20251001_0002"
branch_labels = None
depends_on = None


def upgrade():
    # Add new columns to criterion table
    op.add_column(
        "criterion",
        sa.Column("weight", sa.Float(), nullable=False, server_default="1.0"),
    )
    op.add_column(
        "criterion",
        sa.Column("scale_min", sa.Integer(), nullable=False, server_default="1"),
    )
    op.add_column(
        "criterion",
        sa.Column("scale_max", sa.Integer(), nullable=False, server_default="5"),
    )
    op.add_column(
        "criterion",
        sa.Column(
            "requires_photo", sa.Boolean(), nullable=False, server_default="false"
        ),
    )
    op.add_column(
        "criterion",
        sa.Column(
            "requires_measurement", sa.Boolean(), nullable=False, server_default="false"
        ),
    )
    op.add_column(
        "criterion", sa.Column("measurement_unit", sa.String(length=50), nullable=True)
    )
    op.add_column(
        "criterion",
        sa.Column("is_checklist", sa.Boolean(), nullable=False, server_default="false"),
    )
    op.add_column(
        "criterion",
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default="true"),
    )

    # Add new columns to criterion_answer table
    op.add_column(
        "criterion_answer", sa.Column("measurement_value", sa.Float(), nullable=True)
    )
    op.add_column(
        "criterion_answer",
        sa.Column("measurement_unit", sa.String(length=50), nullable=True),
    )
    op.add_column(
        "criterion_answer", sa.Column("time_value", sa.Integer(), nullable=True)
    )
    op.add_column(
        "criterion_answer", sa.Column("checklist_items", sa.Text(), nullable=True)
    )
    op.add_column(
        "criterion_answer", sa.Column("is_positive", sa.Boolean(), nullable=True)
    )
    op.add_column(
        "criterion_answer", sa.Column("evidence_photos", sa.Text(), nullable=True)
    )

    # Make rate and comment nullable in criterion_answer
    op.alter_column("criterion_answer", "rate", nullable=True)
    op.alter_column("criterion_answer", "comment", nullable=True)


def downgrade():
    # Remove new columns from criterion_answer
    op.drop_column("criterion_answer", "evidence_photos")
    op.drop_column("criterion_answer", "is_positive")
    op.drop_column("criterion_answer", "checklist_items")
    op.drop_column("criterion_answer", "time_value")
    op.drop_column("criterion_answer", "measurement_unit")
    op.drop_column("criterion_answer", "measurement_value")

    # Make rate and comment not nullable again
    op.alter_column("criterion_answer", "comment", nullable=False)
    op.alter_column("criterion_answer", "rate", nullable=False)

    # Remove new columns from criterion
    op.drop_column("criterion", "is_active")
    op.drop_column("criterion", "is_checklist")
    op.drop_column("criterion", "measurement_unit")
    op.drop_column("criterion", "requires_measurement")
    op.drop_column("criterion", "requires_photo")
    op.drop_column("criterion", "scale_max")
    op.drop_column("criterion", "scale_min")
    op.drop_column("criterion", "weight")
