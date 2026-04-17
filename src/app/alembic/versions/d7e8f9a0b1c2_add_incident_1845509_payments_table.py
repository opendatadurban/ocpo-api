"""add incident__payments table

Revision ID: d7e8f9a0b1c2
Revises: c1a2b3c4d5e6
Create Date: 2026-03-17

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "d7e8f9a0b1c2"
down_revision: Union[str, None] = "c1a2b3c4d5e6"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "incident__payments",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("natural_key", sa.String(length=512), nullable=False),
        sa.Column("source_file", sa.String(length=255), nullable=True),
        sa.Column(
            "loaded_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column("installation_id", sa.String(length=255), nullable=True),
        sa.Column("department_name", sa.String(length=255), nullable=True),
        sa.Column("entity_nr", sa.String(length=255), nullable=True),
        sa.Column("entity_number_type", sa.String(length=255), nullable=True),
        sa.Column("entity_type_number", sa.String(length=255), nullable=True),
        sa.Column("payment_name", sa.String(length=255), nullable=True),
        sa.Column("disbursement_nr", sa.String(length=255), nullable=True),
        sa.Column("disbursement_amt", sa.Numeric(18, 2), nullable=True),
        sa.Column("disbursement_date", sa.Date(), nullable=True),
        sa.Column("action_date", sa.Date(), nullable=True),
        sa.Column("payment_nr", sa.String(length=255), nullable=True),
        sa.Column("payment_method", sa.String(length=255), nullable=True),
        sa.Column("payment_amt", sa.Numeric(18, 2), nullable=True),
        sa.Column("payment_status_code", sa.String(length=255), nullable=True),
        sa.Column("source_doc_code", sa.String(length=255), nullable=True),
        sa.Column("invoice_amount", sa.Numeric(18, 2), nullable=True),
        sa.Column("invoice_item_line", sa.String(length=255), nullable=True),
        sa.Column("source_doc_nr", sa.String(length=255), nullable=True),
        sa.Column("source_document_date", sa.Date(), nullable=True),
        sa.Column("purchase_order_nr", sa.String(length=255), nullable=True),
        sa.Column("payment_desc", sa.String(length=1024), nullable=True),
        sa.Column("payment_capturer", sa.String(length=255), nullable=True),
        sa.Column("payment_captured_date", sa.Date(), nullable=True),
        sa.Column("payment_authoriser", sa.String(length=255), nullable=True),
        sa.Column("payment_authorised_date", sa.Date(), nullable=True),
        sa.Column("payment_settlement_date", sa.Date(), nullable=True),
        sa.Column("financial_trans_nr", sa.String(length=255), nullable=True),
        sa.Column("transaction_tpe", sa.String(length=255), nullable=True),
        sa.Column("entity_bank_acc_status", sa.String(length=255), nullable=True),
        sa.Column("bank_name", sa.String(length=255), nullable=True),
        sa.Column("branch_name", sa.String(length=255), nullable=True),
        sa.Column("branch_code", sa.String(length=255), nullable=True),
        sa.Column("account_type", sa.String(length=255), nullable=True),
        sa.Column("bank_account_nr", sa.String(length=255), nullable=True),
        sa.Column("bank_line_nr", sa.String(length=255), nullable=True),
        sa.Column("registered_bank_account_holder", sa.String(length=255), nullable=True),
        sa.Column("bank_detail_capturer", sa.String(length=255), nullable=True),
        sa.Column("bank_detail_authoriser", sa.String(length=255), nullable=True),
        sa.Column("postmth", sa.String(length=64), nullable=True),
        sa.Column("transaction_amount", sa.Numeric(18, 2), nullable=True),
        sa.Column("transaction_line_nr", sa.String(length=255), nullable=True),
        sa.Column("item_lvl_3_nr", sa.String(length=255), nullable=True),
        sa.Column("item_lvl_3_desc", sa.String(length=255), nullable=True),
        sa.Column("item_lvl_4_nr", sa.String(length=255), nullable=True),
        sa.Column("item_lvl_4_desc", sa.String(length=255), nullable=True),
        sa.Column("item_post_nr", sa.String(length=255), nullable=True),
        sa.Column("item_post_desc", sa.String(length=255), nullable=True),
        sa.Column("infr_post_nr", sa.String(length=255), nullable=True),
        sa.Column("infr_post_desc", sa.String(length=255), nullable=True),
        sa.Column("objt_post_nr", sa.String(length=255), nullable=True),
        sa.Column("objt_post_desc", sa.String(length=255), nullable=True),
        sa.Column("resp_post_nr", sa.String(length=255), nullable=True),
        sa.Column("resp_post_desc", sa.String(length=255), nullable=True),
        sa.Column("fund_post_nr", sa.String(length=255), nullable=True),
        sa.Column("fund_post_desc", sa.String(length=255), nullable=True),
        sa.Column("proj_post_nr", sa.String(length=255), nullable=True),
        sa.Column("proj_post_desc", sa.String(length=255), nullable=True),
        sa.Column("asst_post_nr", sa.String(length=255), nullable=True),
        sa.Column("asst_post_desc", sa.String(length=255), nullable=True),
        sa.Column("regn_post_nr", sa.String(length=255), nullable=True),
        sa.Column("regn_post_desc", sa.String(length=255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("natural_key"),
    )
    op.create_index(
        op.f("ix_incident__payments_natural_key"),
        "incident__payments",
        ["natural_key"],
        unique=True,
    )
    op.create_index(
        op.f("ix_incident__payments_postmth"),
        "incident__payments",
        ["postmth"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(op.f("ix_incident__payments_postmth"), table_name="incident__payments")
    op.drop_index(op.f("ix_incident__payments_natural_key"), table_name="incident__payments")
    op.drop_table("incident__payments")

