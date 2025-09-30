"""Add Django-compatible fields to User model

Revision ID: 2025-10-01_0002
Revises: 2025-09-29_0001
Create Date: 2025-10-01 01:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "2025-10-01_0002"
down_revision = "2025-09-29_0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Add Django-compatible fields to user table
    op.add_column(
        "user",
        sa.Column("username", sa.String(length=150), nullable=False, server_default=""),
    )
    op.add_column("user", sa.Column("last_login", sa.DateTime(), nullable=True))
    op.add_column(
        "user",
        sa.Column("is_superuser", sa.Boolean(), nullable=False, server_default="false"),
    )
    op.add_column(
        "user",
        sa.Column("is_staff", sa.Boolean(), nullable=False, server_default="false"),
    )
    op.add_column(
        "user",
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default="true"),
    )
    op.add_column(
        "user",
        sa.Column(
            "date_joined",
            sa.DateTime(),
            nullable=False,
            server_default=sa.text("CURRENT_TIMESTAMP"),
        ),
    )

    # Create unique constraint for username
    op.create_unique_constraint("uq_user_username", "user", ["username"])

    # Update existing users with proper Django auth fields
    op.execute(
        """
        UPDATE "user" SET
            username = email,
            is_staff = TRUE,
            is_active = TRUE,
            is_superuser = FALSE,
            date_joined = created_at
        WHERE username = '';
    """
    )


def downgrade() -> None:
    # Remove Django-compatible fields
    op.drop_constraint("uq_user_username", "user", type_="unique")
    op.drop_column("user", "date_joined")
    op.drop_column("user", "is_active")
    op.drop_column("user", "is_staff")
    op.drop_column("user", "is_superuser")
    op.drop_column("user", "last_login")
    op.drop_column("user", "username")
