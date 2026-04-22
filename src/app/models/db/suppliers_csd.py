import uuid

from sqlalchemy import Boolean, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.db import SQLBase


class CsdSupplierInDb(SQLBase):
    """Central Supplier Database (CSD) supplier master row."""

    __tablename__ = "csd_suppliers"

    supplier_number: Mapped[str] = mapped_column(String(64), primary_key=True)
    supplier_type: Mapped[str | None] = mapped_column(String(64), nullable=True)
    supplier_name: Mapped[str | None] = mapped_column(String(512), nullable=True)
    csd_supplier_number: Mapped[str | None] = mapped_column(String(128), nullable=True)
    bank_acct_num: Mapped[str | None] = mapped_column(String(128), nullable=True)
    csd_supplier_number_source: Mapped[str | None] = mapped_column(String(128), nullable=True)

    directors: Mapped[list["DirectorInDb"]] = relationship("DirectorInDb", back_populates="supplier")
    bank_accounts: Mapped[list["SupplierBankAccountInDb"]] = relationship(
        "SupplierBankAccountInDb", back_populates="supplier"
    )
    bas_spend: Mapped[list["BasSpendInDb"]] = relationship(
        "BasSpendInDb", back_populates="supplier"
    )


class DirectorInDb(SQLBase):
    """Director / ownership disclosure linked to a CSD supplier."""

    __tablename__ = "directors"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    supplier_number: Mapped[str] = mapped_column(
        String(64), ForeignKey("csd_suppliers.supplier_number", ondelete="CASCADE"), nullable=False, index=True
    )

    director_id_type: Mapped[str | None] = mapped_column(String(64), nullable=True)
    identification_number: Mapped[str | None] = mapped_column(
        String(128), nullable=True, index=True
    )
    director_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    director_surname: Mapped[str | None] = mapped_column(String(255), nullable=True)
    director_gender: Mapped[str | None] = mapped_column(String(32), nullable=True)
    ethnic_group_code: Mapped[str | None] = mapped_column(String(32), nullable=True)
    ownership_percentage: Mapped[float | None] = mapped_column(Numeric(7, 4), nullable=True)
    supplier_name: Mapped[str | None] = mapped_column(String(512), nullable=True)
    email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    cellphone_number: Mapped[str | None] = mapped_column(String(64), nullable=True)
    website_address: Mapped[str | None] = mapped_column(String(512), nullable=True)
    government_employee: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    supplier: Mapped["CsdSupplierInDb"] = relationship("CsdSupplierInDb", back_populates="directors")


class SupplierBankAccountInDb(SQLBase):
    """Bank account details for a CSD supplier."""

    __tablename__ = "supplier_bank_accounts"

    supplier_number: Mapped[str] = mapped_column(
        String(64), ForeignKey("csd_suppliers.supplier_number", ondelete="CASCADE"), primary_key=True
    )
    bank_account_id: Mapped[str] = mapped_column(String(128), primary_key=True)

    is_preferred_account: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    is_foreign_bank_account: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    account_holder: Mapped[str | None] = mapped_column(String(512), nullable=True)
    bank_account_type_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
    bank_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    bank_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
    branch_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    branch_number: Mapped[str | None] = mapped_column(String(64), nullable=True)
    account_number: Mapped[str | None] = mapped_column(String(128), nullable=True)

    supplier: Mapped["CsdSupplierInDb"] = relationship("CsdSupplierInDb", back_populates="bank_accounts")


class BasSpendInDb(SQLBase):
    """BAS spend lines for a CSD supplier entity (links on CSD supplier number / supplier_number)."""

    __tablename__ = "bas_spend"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    supplier_number: Mapped[str] = mapped_column(
        String(64),
        ForeignKey("csd_suppliers.supplier_number", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    dept_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
    post_month: Mapped[str | None] = mapped_column(String(32), nullable=True)
    total_trans_amount: Mapped[float | None] = mapped_column(Numeric(18, 2), nullable=True)
    disbursement_date: Mapped[str | None] = mapped_column(String(64), nullable=True)
    disbursement_post_date: Mapped[str | None] = mapped_column(String(64), nullable=True)
    fiscal_year: Mapped[str | None] = mapped_column(String(16), nullable=True)
    fiscal_period: Mapped[str | None] = mapped_column(String(16), nullable=True)
    item_parent_lvl3_descr: Mapped[str | None] = mapped_column(String(512), nullable=True)

    supplier: Mapped["CsdSupplierInDb"] = relationship("CsdSupplierInDb", back_populates="bas_spend")
