import uuid
from datetime import date, datetime

from pydantic import BaseModel, ConfigDict


class IncidentPaymentPublic(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    natural_key: str
    source_file: str | None
    loaded_at: datetime

    installation_id: str | None
    department_name: str | None
    entity_nr: str | None
    entity_number_type: str | None
    entity_type_number: str | None
    payment_name: str | None

    disbursement_nr: str | None
    disbursement_amt: float | None
    disbursement_date: date | None
    action_date: date | None

    payment_nr: str | None
    payment_method: str | None
    payment_amt: float | None
    payment_status_code: str | None

    source_doc_code: str | None
    invoice_amount: float | None
    invoice_item_line: str | None
    source_doc_nr: str | None
    source_document_date: date | None
    purchase_order_nr: str | None

    payment_desc: str | None
    payment_capturer: str | None
    payment_captured_date: date | None
    payment_authoriser: str | None
    payment_authorised_date: date | None
    payment_settlement_date: date | None

    financial_trans_nr: str | None
    transaction_tpe: str | None
    entity_bank_acc_status: str | None
    bank_name: str | None
    branch_name: str | None
    branch_code: str | None
    account_type: str | None
    bank_account_nr: str | None
    bank_line_nr: str | None
    registered_bank_account_holder: str | None
    bank_detail_capturer: str | None
    bank_detail_authoriser: str | None

    postmth: str | None
    transaction_amount: float | None
    transaction_line_nr: str | None

    item_lvl_3_nr: str | None
    item_lvl_3_desc: str | None
    item_lvl_4_nr: str | None
    item_lvl_4_desc: str | None

    item_post_nr: str | None
    item_post_desc: str | None
    infr_post_nr: str | None
    infr_post_desc: str | None
    objt_post_nr: str | None
    objt_post_desc: str | None
    resp_post_nr: str | None
    resp_post_desc: str | None
    fund_post_nr: str | None
    fund_post_desc: str | None
    proj_post_nr: str | None
    proj_post_desc: str | None
    asst_post_nr: str | None
    asst_post_desc: str | None
    regn_post_nr: str | None
    regn_post_desc: str | None


class IncidentPaymentsResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    data: list[IncidentPaymentPublic]
    count: int

