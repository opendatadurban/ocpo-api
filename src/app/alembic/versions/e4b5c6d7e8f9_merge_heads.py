"""merge heads

Revision ID: e4b5c6d7e8f9
Revises: 1d5ca4f27d93, d7e8f9a0b1c2
Create Date: 2026-03-17

"""

from typing import Sequence, Union

from alembic import op  # noqa: F401


# revision identifiers, used by Alembic.
revision: str = "e4b5c6d7e8f9"
down_revision: Union[str, tuple[str, str], None] = ("1d5ca4f27d93", "d7e8f9a0b1c2")
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # This revision only merges multiple heads.
    pass


def downgrade() -> None:
    # Downgrading a merge revision splits the branches again.
    pass

