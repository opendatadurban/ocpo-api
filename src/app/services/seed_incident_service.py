import hashlib
from datetime import date, datetime
from pathlib import Path
from typing import Any

from openpyxl import load_workbook
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import func

from app.models.db.incidents import IncidentPaymentInDb


EXCEL_TO_FIELD: dict[str, str] = {
    "Installation ID": "installation_id",
    "Department name": "department_name",
    "Entity Nr": "entity_nr",
    "Entity Number Type": "entity_number_type",
    "Entity Type Number": "entity_type_number",
    "Payment Name": "payment_name",
    "Disbursement Nr": "disbursement_nr",
    "Disbursement Amt": "disbursement_amt",
    "Disbursement Date": "disbursement_date",
    "Action Date": "action_date",
    "Payment Nr": "payment_nr",
    "Payment Method": "payment_method",
    "Payment Amt": "payment_amt",
    "PAYMENT STATUS CODE": "payment_status_code",
    "Source Doc Code": "source_doc_code",
    "Invoice Amount": "invoice_amount",
    "Invoice Item Line": "invoice_item_line",
    "Source Doc Nr": "source_doc_nr",
    "Source Document Date": "source_document_date",
    "Purchase Order Nr": "purchase_order_nr",
    "Payment Desc": "payment_desc",
    "Payment Capturer": "payment_capturer",
    "Payment Captured Date": "payment_captured_date",
    "Payment Authoriser": "payment_authoriser",
    "Payment Authorised Date": "payment_authorised_date",
    "Payment Settlement Date": "payment_settlement_date",
    "Financial Trans Nr": "financial_trans_nr",
    "Transaction Tpe": "transaction_tpe",
    "Entity Bank Acc Status": "entity_bank_acc_status",
    "Bank Name": "bank_name",
    "Branch Name": "branch_name",
    "Branch Code": "branch_code",
    "Account Type": "account_type",
    "Bank Account Nr": "bank_account_nr",
    "Bank Line Nr": "bank_line_nr",
    "Registered Bank Account Holder": "registered_bank_account_holder",
    "Bank Detail Capturer": "bank_detail_capturer",
    "Bank Detail Authoriser": "bank_detail_authoriser",
    "Postmth": "postmth",
    "Transaction Amount": "transaction_amount",
    "Transaction Line Nr": "transaction_line_nr",
    "Item Lvl 3 Nr": "item_lvl_3_nr",
    "Item Lvl 3 Desc": "item_lvl_3_desc",
    "Item Lvl 4 Nr": "item_lvl_4_nr",
    "Item Lvl 4 Desc": "item_lvl_4_desc",
    "Item Post Nr:": "item_post_nr",
    "Item Post Desc:": "item_post_desc",
    "Infr Post Nr:": "infr_post_nr",
    "Infr Post Desc:": "infr_post_desc",
    "Objt Post Nr:": "objt_post_nr",
    "Objt Post Desc:": "objt_post_desc",
    "Resp Post Nr:": "resp_post_nr",
    "Resp Post Desc:": "resp_post_desc",
    "Fund Post Nr:": "fund_post_nr",
    "Fund Post Desc:": "fund_post_desc",
    "Proj Post Nr:": "proj_post_nr",
    "Proj Post Desc:": "proj_post_desc",
    "Asst Post Nr:": "asst_post_nr",
    "Asst Post Desc:": "asst_post_desc",
    "Regn Post Nr:": "regn_post_nr",
    "Regn Post Desc:": "regn_post_desc",
}


NATURAL_KEY_FIELDS = (
    "installation_id",
    "disbursement_nr",
    "payment_nr",
    "financial_trans_nr",
    "transaction_line_nr",
    "postmth",
)


def _as_date(v: Any) -> date | None:
    if v is None or v == "":
        return None
    if isinstance(v, date) and not isinstance(v, datetime):
        return v
    if isinstance(v, datetime):
        return v.date()
    return None


def _as_float(v: Any) -> float | None:
    if v is None or v == "":
        return None
    if isinstance(v, (int, float)):
        return float(v)
    try:
        return float(str(v).replace(",", ""))
    except Exception:
        return None


def _as_str(v: Any) -> str | None:
    if v is None or v == "":
        return None
    if isinstance(v, str):
        s = v.strip()
        return s or None
    return str(v).strip() or None


def _natural_key(row: dict[str, Any]) -> str:
    parts = [str(row.get(k) or "").strip() for k in NATURAL_KEY_FIELDS]
    if any(parts):
        return "|".join(parts)
    # fallback: hash of all values (stable ordering)
    blob = "|".join(str(row.get(k) or "") for k in sorted(row.keys()))
    return "hash:" + hashlib.sha256(blob.encode("utf-8")).hexdigest()


async def seed_incident_from_xlsx(
    *,
    session: AsyncSession,
    xlsx_path: str,
) -> int:
    """
    Idempotent monthly loader:
    - Reads the XLSX
    - Maps columns to fields
    - Upserts rows on `natural_key`
    """
    path = Path(xlsx_path)
    wb = load_workbook(path, read_only=True, data_only=True)
    ws = wb.active

    header = [c.value for c in next(ws.iter_rows(min_row=1, max_row=1))]
    col_idx_to_field: dict[int, str] = {}
    for i, h in enumerate(header):
        if h in EXCEL_TO_FIELD:
            col_idx_to_field[i] = EXCEL_TO_FIELD[h]

    inserted_or_updated = 0
    for row_cells in ws.iter_rows(min_row=2):
        raw: dict[str, Any] = {}
        for i, c in enumerate(row_cells):
            field = col_idx_to_field.get(i)
            if not field:
                continue
            raw[field] = c.value

        if not any(v not in (None, "") for v in raw.values()):
            continue

        # Coerce types
        raw["disbursement_amt"] = _as_float(raw.get("disbursement_amt"))
        raw["payment_amt"] = _as_float(raw.get("payment_amt"))
        raw["invoice_amount"] = _as_float(raw.get("invoice_amount"))
        raw["transaction_amount"] = _as_float(raw.get("transaction_amount"))

        for k in (
            "disbursement_date",
            "action_date",
            "source_document_date",
            "payment_captured_date",
            "payment_authorised_date",
            "payment_settlement_date",
        ):
            raw[k] = _as_date(raw.get(k))

        # Everything else should be stored as strings (Excel typing varies month to month)
        for k, v in list(raw.items()):
            if k in (
                "disbursement_amt",
                "payment_amt",
                "invoice_amount",
                "transaction_amount",
                "disbursement_date",
                "action_date",
                "source_document_date",
                "payment_captured_date",
                "payment_authorised_date",
                "payment_settlement_date",
            ):
                continue
            raw[k] = _as_str(v)

        raw["natural_key"] = _natural_key(raw)
        raw["source_file"] = path.name

        stmt = pg_insert(IncidentPaymentInDb).values(**raw)
        stmt = stmt.on_conflict_do_update(
            index_elements=[IncidentPaymentInDb.natural_key],
            set_={
                **raw,
                "loaded_at": func.now(),
            },
        )
        await session.execute(stmt)
        inserted_or_updated += 1

    await session.commit()
    return inserted_or_updated

