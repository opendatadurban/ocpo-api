"""add csd_suppliers directors supplier_bank_accounts tables

Revision ID: b3c4d5e6f7a8
Revises: 9f8e7d6c5b4a
Create Date: 2026-04-22

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "b3c4d5e6f7a8"
down_revision: Union[str, None] = "9f8e7d6c5b4a"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "csd_suppliers",
        sa.Column("supplier_number", sa.String(length=64), nullable=False),
        sa.Column("supplier_type", sa.String(length=64), nullable=True),
        sa.Column("supplier_name", sa.String(length=512), nullable=True),
        sa.Column("csd_supplier_number", sa.String(length=128), nullable=True),
        sa.Column("bank_acct_num", sa.String(length=128), nullable=True),
        sa.Column("csd_supplier_number_source", sa.String(length=128), nullable=True),
        sa.PrimaryKeyConstraint("supplier_number"),
    )
    op.create_table(
        "directors",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("supplier_number", sa.String(length=64), nullable=False),
        sa.Column("director_id_type", sa.String(length=64), nullable=True),
        sa.Column("identification_number", sa.String(length=128), nullable=True),
        sa.Column("director_name", sa.String(length=255), nullable=True),
        sa.Column("director_surname", sa.String(length=255), nullable=True),
        sa.Column("director_gender", sa.String(length=32), nullable=True),
        sa.Column("ethnic_group_code", sa.String(length=32), nullable=True),
        sa.Column("ownership_percentage", sa.Numeric(7, 4), nullable=True),
        sa.Column("supplier_name", sa.String(length=512), nullable=True),
        sa.Column("email", sa.String(length=255), nullable=True),
        sa.Column("cellphone_number", sa.String(length=64), nullable=True),
        sa.Column("website_address", sa.String(length=512), nullable=True),
        sa.Column("government_employee", sa.Boolean(), nullable=False),
        sa.ForeignKeyConstraint(
            ["supplier_number"],
            ["csd_suppliers.supplier_number"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_directors_supplier_number"), "directors", ["supplier_number"], unique=False)
    op.create_table(
        "supplier_bank_accounts",
        sa.Column("supplier_number", sa.String(length=64), nullable=False),
        sa.Column("bank_account_id", sa.String(length=128), nullable=False),
        sa.Column("is_preferred_account", sa.Boolean(), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.Column("is_foreign_bank_account", sa.Boolean(), nullable=False),
        sa.Column("account_holder", sa.String(length=512), nullable=True),
        sa.Column("bank_account_type_code", sa.String(length=64), nullable=True),
        sa.Column("bank_name", sa.String(length=255), nullable=True),
        sa.Column("bank_code", sa.String(length=64), nullable=True),
        sa.Column("branch_name", sa.String(length=255), nullable=True),
        sa.Column("branch_number", sa.String(length=64), nullable=True),
        sa.Column("account_number", sa.String(length=128), nullable=True),
        sa.ForeignKeyConstraint(
            ["supplier_number"],
            ["csd_suppliers.supplier_number"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("supplier_number", "bank_account_id"),
    )


def downgrade() -> None:
    op.drop_table("supplier_bank_accounts")
    op.drop_index(op.f("ix_directors_supplier_number"), table_name="directors")
    op.drop_table("directors")
    op.drop_table("csd_suppliers")
