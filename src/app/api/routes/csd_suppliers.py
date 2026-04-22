import uuid
from typing import Any

from fastapi import APIRouter, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import CurrentUser, SessionDep
from app.crud.csd_suppliers import CRUDCsdSuppliers
from app.models.api.suppliers_csd import (
    BasSpendPublic,
    CsdSupplierLinkedContext,
    CsdSupplierLookupByDirectorResponse,
    CsdSupplierPublic,
    DirectorPublic,
    SupplierBankAccountPublic,
)
from app.models.db.suppliers_csd import DirectorInDb

router = APIRouter(
    prefix="/csd-suppliers",
    tags=["csd-suppliers"],
)


def _norm_q(value: str | None) -> str | None:
    if value is None:
        return None
    t = value.strip()
    return t if t else None


async def _linked_context(
    session: AsyncSession,
    supplier_number: str,
    matched_director_ids: list[uuid.UUID],
) -> CsdSupplierLinkedContext | None:
    supplier = await CRUDCsdSuppliers.get_supplier(session, supplier_number)
    if not supplier:
        return None
    directors = await CRUDCsdSuppliers.list_directors_for_supplier(
        session, supplier_number
    )
    bank_accounts = await CRUDCsdSuppliers.list_bank_accounts_for_supplier(
        session, supplier_number
    )
    bas_spend = await CRUDCsdSuppliers.list_bas_spend_for_supplier(
        session, supplier_number
    )
    return CsdSupplierLinkedContext(
        supplier=CsdSupplierPublic.model_validate(supplier),
        directors=[DirectorPublic.model_validate(d) for d in directors],
        bank_accounts=[SupplierBankAccountPublic.model_validate(b) for b in bank_accounts],
        bas_spend=[BasSpendPublic.model_validate(x) for x in bas_spend],
        matched_director_ids=matched_director_ids,
    )


@router.get(
    "/lookup",
    response_model=CsdSupplierLookupByDirectorResponse,
)
async def lookup_csd_suppliers_by_director(
    session: SessionDep,
    identification_number: str | None = Query(
        default=None,
        max_length=128,
        description="Exact match on a director's identification number (trims whitespace).",
    ),
    supplier_name: str | None = Query(
        default=None,
        max_length=512,
        description="Case-insensitive match on CSD or director `supplier_name` (trims whitespace).",
    ),
) -> Any:
    """
    Resolve **csd_suppliers** plus all **directors**, **supplier_bank_accounts**, and **bas_spend**
    for the same `supplier_number`.

    - If `identification_number` is set, every director row with that value is found; for each
      distinct `supplier_number` on those rows, the full related supplier, all directors, all
      bank accounts, and all BAS spend lines for that supplier are returned. `matched_director_ids`
      lists director primary keys that matched the identification filter for that supplier.

    - If only `supplier_name` is set, all suppliers with that name (on the master and/or
      director row) are returned with the same nested payload. `matched_director_ids` is empty.

    - If `identification_number` and `supplier_name` are both set, `identification_number` wins
      (name is ignored).
    """
    ident = _norm_q(identification_number)
    name = _norm_q(supplier_name)

    if ident is None and name is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Query identification_number and/or supplier_name (at least one required).",
        )

    results: list[CsdSupplierLinkedContext] = []

    if ident is not None:
        stmt = select(DirectorInDb).where(
            DirectorInDb.identification_number == ident
        )
        matches = list((await session.scalars(stmt)).all())
        by_supplier: dict[str, list[DirectorInDb]] = {}
        for d in matches:
            by_supplier.setdefault(d.supplier_number, []).append(d)
        for sn, group in by_supplier.items():
            matched_ids = [x.id for x in group]
            ctx = await _linked_context(session, sn, matched_ids)
            if ctx is not None:
                results.append(ctx)
        return CsdSupplierLookupByDirectorResponse(results=results, count=len(results))

    assert name is not None
    numbers = await CRUDCsdSuppliers.list_supplier_numbers_by_supplier_name(
        session, name
    )
    for sn in sorted(numbers):
        ctx = await _linked_context(session, sn, [])
        if ctx is not None:
            results.append(ctx)
    return CsdSupplierLookupByDirectorResponse(results=results, count=len(results))


@router.get(
    "/{supplier_number}",
    response_model=CsdSupplierLinkedContext,
)
async def get_csd_supplier_linked(
    session: SessionDep,
    supplier_number: str,
) -> Any:
    """
    Return the CSD supplier, all of its directors, all bank accounts, and all BAS spend lines for
    the given `supplier_number`.
    """
    if len(supplier_number) > 64:
        raise HTTPException(status_code=400, detail="supplier_number is too long")

    ctx = await _linked_context(session, supplier_number, [])
    if ctx is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Supplier not found",
        )
    return ctx
