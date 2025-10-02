"""Fix promocode_activation foreign key constraint

Revision ID: 0003
Revises: 20251001_0002_add_django_compatible_fields_to_user
Create Date: 2025-10-02 02:45:00.000000

"""
from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "0003"
down_revision: str | None = "20251001_0002_add_django_compatible_fields_to_user"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # Drop the incorrect foreign key constraint that references role table
    op.drop_constraint(
        "fk__promocode_activation__user_id__role",
        "promocode_activation",
        type_="foreignkey"
    )
    
    # Add the correct foreign key constraint that references user table
    op.create_foreign_key(
        "fk__promocode_activation__user_id__user",
        "promocode_activation",
        "user",
        ["user_id"],
        ["id"],
        ondelete="CASCADE"
    )


def downgrade() -> None:
    # Drop the correct foreign key constraint
    op.drop_constraint(
        "fk__promocode_activation__user_id__user",
        "promocode_activation",
        type_="foreignkey"
    )
    
    # Restore the incorrect foreign key constraint (for rollback purposes)
    op.create_foreign_key(
        "fk__promocode_activation__user_id__role",
        "promocode_activation",
        "role",
        ["user_id"],
        ["id"],
        ondelete="CASCADE"
    )
