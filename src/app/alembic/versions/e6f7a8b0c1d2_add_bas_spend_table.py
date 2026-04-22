"""add bas_spend table

Revision ID: e6f7a8b0c1d2
Revises: d5e6f7a8b0c1
Create Date: 2026-04-22

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "e6f7a8b0c1d2"
down_revision: Union[str, None] = "d5e6f7a8b0c1"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "bas_spend",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("supplier_number", sa.String(length=64), nullable=False),
        sa.Column("dept_code", sa.String(length=64), nullable=True),
        sa.Column("post_month", sa.String(length=32), nullable=True),
        sa.Column("total_trans_amount", sa.Numeric(18, 2), nullable=True),
        sa.Column("disbursement_date", sa.String(length=64), nullable=True),
        sa.Column("disbursement_post_date", sa.String(length=64), nullable=True),
        sa.Column("fiscal_year", sa.String(length=16), nullable=True),
        sa.Column("fiscal_period", sa.String(length=16), nullable=True),
        sa.Column("item_parent_lvl3_descr", sa.String(length=512), nullable=True),
        sa.ForeignKeyConstraint(
            ["supplier_number"],
            ["csd_suppliers.supplier_number"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        op.f("ix_bas_spend_supplier_number"),
        "bas_spend",
        ["supplier_number"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(op.f("ix_bas_spend_supplier_number"), table_name="bas_spend")
    op.drop_table("bas_spend")
