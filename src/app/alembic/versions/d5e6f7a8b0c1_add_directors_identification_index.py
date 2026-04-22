"""add index on directors.identification_number

Revision ID: d5e6f7a8b0c1
Revises: c4d5e6f7a8b0
Create Date: 2026-04-22

"""

from typing import Sequence, Union

from alembic import op


revision: str = "d5e6f7a8b0c1"
down_revision: Union[str, None] = "c4d5e6f7a8b0"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_index(
        op.f("ix_directors_identification_number"),
        "directors",
        ["identification_number"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(op.f("ix_directors_identification_number"), table_name="directors")
