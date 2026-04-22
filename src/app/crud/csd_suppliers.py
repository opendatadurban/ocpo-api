from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.db.suppliers_csd import (
    BasSpendInDb,
    CsdSupplierInDb,
    DirectorInDb,
    SupplierBankAccountInDb,
)


class CRUDCsdSuppliers:
    """Read helpers for CSD suppliers, directors, and bank accounts."""

    @staticmethod
    async def list_supplier_numbers_by_supplier_name(
        session: AsyncSession, supplier_name: str
    ) -> set[str]:
        """Suppliers where master name or a director's supplier_name matches (case-insensitive, trimmed)."""
        name = supplier_name.strip()
        q1 = select(CsdSupplierInDb.supplier_number).where(
            func.lower(func.trim(CsdSupplierInDb.supplier_name)) == func.lower(name)
        )
        q2 = select(DirectorInDb.supplier_number).where(
            func.lower(func.trim(DirectorInDb.supplier_name)) == func.lower(name)
        )
        a = set((await session.scalars(q1)).all())
        b = set((await session.scalars(q2)).all())
        return a | b

    @staticmethod
    async def get_supplier(
        session: AsyncSession, supplier_number: str
    ) -> CsdSupplierInDb | None:
        return await session.get(CsdSupplierInDb, supplier_number)

    @staticmethod
    async def list_directors_for_supplier(
        session: AsyncSession, supplier_number: str
    ) -> list[DirectorInDb]:
        stmt = select(DirectorInDb).where(
            DirectorInDb.supplier_number == supplier_number
        )
        return list((await session.scalars(stmt)).all())

    @staticmethod
    async def list_bank_accounts_for_supplier(
        session: AsyncSession, supplier_number: str
    ) -> list[SupplierBankAccountInDb]:
        stmt = select(SupplierBankAccountInDb).where(
            SupplierBankAccountInDb.supplier_number == supplier_number
        )
        return list((await session.scalars(stmt)).all())

    @staticmethod
    async def list_bas_spend_for_supplier(
        session: AsyncSession, supplier_number: str
    ) -> list[BasSpendInDb]:
        stmt = select(BasSpendInDb).where(
            BasSpendInDb.supplier_number == supplier_number
        ).order_by(BasSpendInDb.post_month.desc())
        return list((await session.scalars(stmt)).all())
