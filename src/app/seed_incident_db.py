import argparse
import asyncio

from app.core.config import settings
from app.core.db import sessionmanager
from app.services.seed_incident_service import seed_incident_from_xlsx


async def _run(xlsx_path: str) -> None:
    url = settings.SQLALCHEMY_DATABASE_URI.unicode_string()
    sessionmanager.init(url)
    try:
        async with sessionmanager.session() as session:
            count = await seed_incident_from_xlsx(
                session=session, xlsx_path=xlsx_path
            )
            print(f"Seeded {count} rows from {xlsx_path}")
    finally:
        if sessionmanager._engine is not None:
            await sessionmanager.close()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Seed Incidents monthly XLSX into the database (idempotent upsert)."
    )
    parser.add_argument("--file", required=True, help="Path to the XLSX file")
    args = parser.parse_args()
    asyncio.run(_run(args.file))


if __name__ == "__main__":
    main()

