import os
import tempfile
from datetime import date
from typing import Any

from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile
from sqlalchemy import func, select

from app.api.deps import CurrentUser, SessionDep, get_current_active_superuser
from app.models.api.incidents import IncidentPaymentPublic, IncidentPaymentsResponse
from app.models.db.incidents import IncidentPaymentInDb
from app.services.seed_incident_service import seed_incident_from_xlsx


router = APIRouter(prefix="/incidents", tags=["incidents"])


def _apply_optional_filters(stmt, **filters):
    for cond in filters.values():
        if cond is not None:
            stmt = stmt.where(cond)
    return stmt


@router.get("/payments", response_model=IncidentPaymentsResponse)
async def get_incident_payments(
    session: SessionDep,
    # Pagination
    skip: int = 0,
    limit: int = 100,
    # Common filters (all optional)
    postmth: str | None = Query(default=None),
    installation_id: str | None = Query(default=None),
    entity_nr: str | None = Query(default=None),
    department_name: str | None = Query(default=None),
    payment_status_code: str | None = Query(default=None),
    disbursement_nr: str | None = Query(default=None),
    payment_nr: str | None = Query(default=None),
    financial_trans_nr: str | None = Query(default=None),
    transaction_line_nr: str | None = Query(default=None),
    purchase_order_nr: str | None = Query(default=None),
    source_doc_nr: str | None = Query(default=None),
    bank_account_nr: str | None = Query(default=None),
    # Date range filters
    disbursement_date_from: date | None = Query(default=None),
    disbursement_date_to: date | None = Query(default=None),
    action_date_from: date | None = Query(default=None),
    action_date_to: date | None = Query(default=None),
) -> Any:
    filters = {
        "postmth": IncidentPaymentInDb.postmth == postmth if postmth else None,
        "installation_id": IncidentPaymentInDb.installation_id == installation_id
        if installation_id
        else None,
        "entity_nr": IncidentPaymentInDb.entity_nr == entity_nr if entity_nr else None,
        "department_name": IncidentPaymentInDb.department_name == department_name
        if department_name
        else None,
        "payment_status_code": IncidentPaymentInDb.payment_status_code
        == payment_status_code
        if payment_status_code
        else None,
        "disbursement_nr": IncidentPaymentInDb.disbursement_nr == disbursement_nr
        if disbursement_nr
        else None,
        "payment_nr": IncidentPaymentInDb.payment_nr == payment_nr if payment_nr else None,
        "financial_trans_nr": IncidentPaymentInDb.financial_trans_nr == financial_trans_nr
        if financial_trans_nr
        else None,
        "transaction_line_nr": IncidentPaymentInDb.transaction_line_nr
        == transaction_line_nr
        if transaction_line_nr
        else None,
        "purchase_order_nr": IncidentPaymentInDb.purchase_order_nr == purchase_order_nr
        if purchase_order_nr
        else None,
        "source_doc_nr": IncidentPaymentInDb.source_doc_nr == source_doc_nr
        if source_doc_nr
        else None,
        "bank_account_nr": IncidentPaymentInDb.bank_account_nr == bank_account_nr
        if bank_account_nr
        else None,
        "disbursement_date_from": IncidentPaymentInDb.disbursement_date
        >= disbursement_date_from
        if disbursement_date_from
        else None,
        "disbursement_date_to": IncidentPaymentInDb.disbursement_date
        <= disbursement_date_to
        if disbursement_date_to
        else None,
        "action_date_from": IncidentPaymentInDb.action_date >= action_date_from
        if action_date_from
        else None,
        "action_date_to": IncidentPaymentInDb.action_date <= action_date_to
        if action_date_to
        else None,
    }

    base_stmt = select(IncidentPaymentInDb)
    base_stmt = _apply_optional_filters(base_stmt, **filters)

    count_stmt = select(func.count()).select_from(IncidentPaymentInDb)
    count_stmt = _apply_optional_filters(count_stmt, **filters)
    total = await session.execute(count_stmt)
    total_count = int(total.scalar() or 0)

    stmt = base_stmt.order_by(IncidentPaymentInDb.loaded_at.desc()).offset(skip).limit(limit)
    rows = await session.execute(stmt)
    items = rows.scalars().all()

    return IncidentPaymentsResponse(
        data=[IncidentPaymentPublic.model_validate(i) for i in items],
        count=total_count,
    )


@router.post("/seed", dependencies=[Depends(get_current_active_superuser)])
async def seed_incidents_from_upload(
    session: SessionDep,
    file: UploadFile = File(...),
) -> Any:
    """
    Upload an XLSX file and seed incident payments (idempotent upsert).

    This is intended for non-technical users; it avoids requiring container paths.
    """
    if not file.filename or not file.filename.lower().endswith(".xlsx"):
        raise HTTPException(status_code=400, detail="Please upload an .xlsx file")

    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx") as tmp:
            tmp_path = tmp.name
            # Stream upload to disk
            while True:
                chunk = await file.read(1024 * 1024)
                if not chunk:
                    break
                tmp.write(chunk)

        count = await seed_incident_from_xlsx(session=session, xlsx_path=tmp_path)
        return {"message": f"Seeded {count} rows from {file.filename}", "count": count}
    finally:
        try:
            await file.close()
        finally:
            if tmp_path and os.path.exists(tmp_path):
                os.remove(tmp_path)

