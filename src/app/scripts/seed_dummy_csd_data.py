"""
Load `data/seed_dummy_csd.json` into the database (CSD suppliers and related rows).

Run from `src` after migrations (uses the same `.env` and URL as the API):

    cd src
    python -m app.scripts.seed_dummy_csd_data

Safe for an empty dev database. Re-running fails if primary keys already exist.
"""

from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path
from uuid import UUID

from app.core.config import settings
from app.core.db import sessionmanager
from app.models.db.suppliers_csd import (
    BasSpendInDb,
    CsdSupplierInDb,
    DirectorInDb,
    SupplierBankAccountInDb,
)

_SEED_NAME = "seed_dummy_csd.json"


def _default_seed_path() -> Path:
    """Resolve `data/seed_dummy_csd.json` for local (`repo/src/app/...`) or image (`/usr/src/app/...`)."""
    here = Path(__file__).resolve()
    candidates = (
        here.parents[3] / "data" / _SEED_NAME,
        here.parents[2] / "data" / _SEED_NAME,
    )
    for p in candidates:
        if p.is_file():
            return p
    return candidates[0]


def _load_payload(path: Path) -> dict:
    if not path.is_file():
        print(f"Seed file not found: {path}", file=sys.stderr)
        sys.exit(1)
    data = json.loads(path.read_text(encoding="utf-8"))
    for key in ("csd_suppliers", "directors", "supplier_bank_accounts", "bas_spend"):
        if key not in data or not isinstance(data[key], list):
            print(f"Invalid seed JSON: missing or non-list key {key!r}", file=sys.stderr)
            sys.exit(1)
    return data


async def _seed(path: Path) -> None:
    payload = _load_payload(path)
    sessionmanager.init(settings.SQLALCHEMY_DATABASE_URI)
    try:
        async with sessionmanager.session() as session:
            for row in payload["csd_suppliers"]:
                session.add(CsdSupplierInDb(**row))
            for row in payload["directors"]:
                session.add(
                    DirectorInDb(
                        id=UUID(row["id"]),
                        supplier_number=row["supplier_number"],
                        director_id_type=row.get("director_id_type"),
                        identification_number=row.get("identification_number"),
                        director_name=row.get("director_name"),
                        director_surname=row.get("director_surname"),
                        director_gender=row.get("director_gender"),
                        ethnic_group_code=row.get("ethnic_group_code"),
                        ownership_percentage=row.get("ownership_percentage"),
                        supplier_name=row.get("supplier_name"),
                        email=row.get("email"),
                        cellphone_number=row.get("cellphone_number"),
                        website_address=row.get("website_address"),
                        government_employee=row.get("government_employee", False),
                    )
                )
            for row in payload["supplier_bank_accounts"]:
                session.add(SupplierBankAccountInDb(**row))
            for row in payload["bas_spend"]:
                session.add(
                    BasSpendInDb(
                        id=UUID(row["id"]),
                        supplier_number=row["supplier_number"],
                        dept_code=row.get("dept_code"),
                        post_month=row.get("post_month"),
                        total_trans_amount=row.get("total_trans_amount"),
                        disbursement_date=row.get("disbursement_date"),
                        disbursement_post_date=row.get("disbursement_post_date"),
                        fiscal_year=row.get("fiscal_year"),
                        fiscal_period=row.get("fiscal_period"),
                        item_parent_lvl3_descr=row.get("item_parent_lvl3_descr"),
                    )
                )
            await session.commit()
    finally:
        await sessionmanager.close()


def main() -> None:
    path = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else _default_seed_path()
    asyncio.run(_seed(path))
    print(f"Seeded CSD dummy data from {path}")


if __name__ == "__main__":
    main()
