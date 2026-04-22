import uuid

from pydantic import BaseModel as PydanticBaseModel, ConfigDict, Field


class CsdSupplierBase(PydanticBaseModel):
    model_config = ConfigDict(from_attributes=True)

    supplier_number: str = Field(max_length=64)
    supplier_type: str | None = Field(default=None, max_length=64)
    supplier_name: str | None = Field(default=None, max_length=512)
    csd_supplier_number: str | None = Field(default=None, max_length=128)
    bank_acct_num: str | None = Field(default=None, max_length=128)
    csd_supplier_number_source: str | None = Field(default=None, max_length=128)


class CsdSupplierPublic(CsdSupplierBase):
    pass


class DirectorBase(PydanticBaseModel):
    model_config = ConfigDict(from_attributes=True)

    supplier_number: str = Field(max_length=64)
    director_id_type: str | None = Field(default=None, max_length=64)
    identification_number: str | None = Field(default=None, max_length=128)
    director_name: str | None = Field(default=None, max_length=255)
    director_surname: str | None = Field(default=None, max_length=255)
    director_gender: str | None = Field(default=None, max_length=32)
    ethnic_group_code: str | None = Field(default=None, max_length=32)
    ownership_percentage: float | None = None
    supplier_name: str | None = Field(default=None, max_length=512)
    email: str | None = Field(default=None, max_length=255)
    cellphone_number: str | None = Field(default=None, max_length=64)
    website_address: str | None = Field(default=None, max_length=512)
    government_employee: bool = False


class DirectorPublic(DirectorBase):
    id: uuid.UUID


class SupplierBankAccountBase(PydanticBaseModel):
    model_config = ConfigDict(from_attributes=True)

    supplier_number: str = Field(max_length=64)
    bank_account_id: str = Field(max_length=128)
    is_preferred_account: bool = False
    is_active: bool = True
    is_foreign_bank_account: bool = False
    account_holder: str | None = Field(default=None, max_length=512)
    bank_account_type_code: str | None = Field(default=None, max_length=64)
    bank_name: str | None = Field(default=None, max_length=255)
    bank_code: str | None = Field(default=None, max_length=64)
    branch_name: str | None = Field(default=None, max_length=255)
    branch_number: str | None = Field(default=None, max_length=64)
    account_number: str | None = Field(default=None, max_length=128)


class SupplierBankAccountPublic(SupplierBankAccountBase):
    pass


class BasSpendPublic(PydanticBaseModel):
    """BAS spend row (source `CSDSupplierNumber` maps to `supplier_number`)."""

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    supplier_number: str = Field(max_length=64)
    dept_code: str | None = Field(default=None, max_length=64)
    post_month: str | None = Field(default=None, max_length=32)
    total_trans_amount: float | None = None
    disbursement_date: str | None = Field(default=None, max_length=64)
    disbursement_post_date: str | None = Field(default=None, max_length=64)
    fiscal_year: str | None = Field(default=None, max_length=16)
    fiscal_period: str | None = Field(default=None, max_length=16)
    item_parent_lvl3_descr: str | None = Field(default=None, max_length=512)


class CsdSuppliersResponse(PydanticBaseModel):
    model_config = ConfigDict(from_attributes=True)

    data: list[CsdSupplierPublic]
    count: int


class DirectorsResponse(PydanticBaseModel):
    model_config = ConfigDict(from_attributes=True)

    data: list[DirectorPublic]
    count: int


class SupplierBankAccountsResponse(PydanticBaseModel):
    model_config = ConfigDict(from_attributes=True)

    data: list[SupplierBankAccountPublic]
    count: int


class CsdSupplierLinkedContext(PydanticBaseModel):
    """CSD supplier with directors, bank accounts, and BAS spend for that supplier."""

    model_config = ConfigDict(from_attributes=True)

    supplier: CsdSupplierPublic
    directors: list[DirectorPublic]
    bank_accounts: list[SupplierBankAccountPublic]
    bas_spend: list[BasSpendPublic]
    matched_director_ids: list[uuid.UUID] = Field(
        default_factory=list,
        description="Director row IDs that matched the identification_number filter (if used).",
    )


class CsdSupplierLookupByDirectorResponse(PydanticBaseModel):
    """One or more suppliers linked from a director or supplier name query."""

    model_config = ConfigDict(from_attributes=True)

    results: list[CsdSupplierLinkedContext]
    count: int
