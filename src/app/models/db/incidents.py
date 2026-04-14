import uuid
from datetime import date, datetime

from sqlalchemy import Date, DateTime, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.models.db import SQLBase


class IncidentPaymentInDb(SQLBase):
    """
    Monthly payment extract seeded from `Incident__DATA.xlsx`.

    Note: Most columns are stored as strings because the source files are Excel
    extracts with inconsistent typing across months. Amount/date fields are typed.
    """

    __tablename__ = "incident__payments"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    # Stable natural key used for idempotent monthly upserts
    natural_key: Mapped[str] = mapped_column(String(512), nullable=False, unique=True, index=True)

    # Lineage / load metadata
    source_file: Mapped[str | None] = mapped_column(String(255), nullable=True)
    loaded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    # === Excel columns ===
    installation_id: Mapped[str | None] = mapped_column(String(255), nullable=True)
    department_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    entity_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    entity_number_type: Mapped[str | None] = mapped_column(String(255), nullable=True)
    entity_type_number: Mapped[str | None] = mapped_column(String(255), nullable=True)
    payment_name: Mapped[str | None] = mapped_column(String(255), nullable=True)

    disbursement_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    disbursement_amt: Mapped[float | None] = mapped_column(Numeric(18, 2), nullable=True)
    disbursement_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    action_date: Mapped[date | None] = mapped_column(Date, nullable=True)

    payment_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    payment_method: Mapped[str | None] = mapped_column(String(255), nullable=True)
    payment_amt: Mapped[float | None] = mapped_column(Numeric(18, 2), nullable=True)
    payment_status_code: Mapped[str | None] = mapped_column(String(255), nullable=True)

    source_doc_code: Mapped[str | None] = mapped_column(String(255), nullable=True)
    invoice_amount: Mapped[float | None] = mapped_column(Numeric(18, 2), nullable=True)
    invoice_item_line: Mapped[str | None] = mapped_column(String(255), nullable=True)
    source_doc_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    source_document_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    purchase_order_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)

    payment_desc: Mapped[str | None] = mapped_column(String(1024), nullable=True)
    payment_capturer: Mapped[str | None] = mapped_column(String(255), nullable=True)
    payment_captured_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    payment_authoriser: Mapped[str | None] = mapped_column(String(255), nullable=True)
    payment_authorised_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    payment_settlement_date: Mapped[date | None] = mapped_column(Date, nullable=True)

    financial_trans_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    transaction_tpe: Mapped[str | None] = mapped_column(String(255), nullable=True)
    entity_bank_acc_status: Mapped[str | None] = mapped_column(String(255), nullable=True)
    bank_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    branch_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    branch_code: Mapped[str | None] = mapped_column(String(255), nullable=True)
    account_type: Mapped[str | None] = mapped_column(String(255), nullable=True)
    bank_account_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    bank_line_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    registered_bank_account_holder: Mapped[str | None] = mapped_column(String(255), nullable=True)
    bank_detail_capturer: Mapped[str | None] = mapped_column(String(255), nullable=True)
    bank_detail_authoriser: Mapped[str | None] = mapped_column(String(255), nullable=True)

    postmth: Mapped[str | None] = mapped_column(String(64), nullable=True, index=True)
    transaction_amount: Mapped[float | None] = mapped_column(Numeric(18, 2), nullable=True)
    transaction_line_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)

    item_lvl_3_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    item_lvl_3_desc: Mapped[str | None] = mapped_column(String(255), nullable=True)
    item_lvl_4_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    item_lvl_4_desc: Mapped[str | None] = mapped_column(String(255), nullable=True)

    item_post_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    item_post_desc: Mapped[str | None] = mapped_column(String(255), nullable=True)
    infr_post_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    infr_post_desc: Mapped[str | None] = mapped_column(String(255), nullable=True)
    objt_post_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    objt_post_desc: Mapped[str | None] = mapped_column(String(255), nullable=True)
    resp_post_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    resp_post_desc: Mapped[str | None] = mapped_column(String(255), nullable=True)
    fund_post_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    fund_post_desc: Mapped[str | None] = mapped_column(String(255), nullable=True)
    proj_post_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    proj_post_desc: Mapped[str | None] = mapped_column(String(255), nullable=True)
    asst_post_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    asst_post_desc: Mapped[str | None] = mapped_column(String(255), nullable=True)
    regn_post_nr: Mapped[str | None] = mapped_column(String(255), nullable=True)
    regn_post_desc: Mapped[str | None] = mapped_column(String(255), nullable=True)

