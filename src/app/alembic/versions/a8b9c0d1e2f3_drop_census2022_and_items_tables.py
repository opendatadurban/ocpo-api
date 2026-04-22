"""drop census2022 tables and legacy items table

Revision ID: a8b9c0d1e2f3
Revises: e6f7a8b0c1d2
Create Date: 2026-04-22

"""

from typing import Sequence, Union

from alembic import context, op
import sqlalchemy as sa


revision: str = "a8b9c0d1e2f3"
down_revision: Union[str, None] = "e6f7a8b0c1d2"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

# Same order as downgrade in 1d5ca4f27d93_census2022.py (FK-safe), then items.
_CENSUS_TABLES: tuple[str, ...] = (
    "Fact_Household_Services_Munic",
    "Fact_Education_Munic",
    "C_GEO_MUNIC",
    "C_GEO_DISTRICT",
    "C_PERSON_P22_EDUFIELD",
    "C_PERSON_P21_EDULEVEL",
    "C_PERSON_P20_EDUINST",
    "C_PERSON_P19_ECD_ATTENDANCE",
    "C_PERSON_P07A_POP_GROUP",
    "C_PERSON_P04_AGE",
    "C_PERSON_P02_SEX",
    "C_HOUSE_H11_REFUSE",
    "C_HOUSE_H10_ENERGY_LIGHTING",
    "C_HOUSE_H09_ENERGY_COOKING",
    "C_HOUSE_H08_TOILET",
    "C_HOUSE_H06_WATERSOURCE",
    "C_HOUSE_H05_WATERPIPED",
    "C_HOUSE_H03_TENURE",
    "C_HOUSE_H02_MAINDWELLING",
    "C_HOUSE_DERH_HSIZE",
    "C_HOUSE_DERH_HHSEX",
    "C_HOUSE_DERH_HHPOP",
    "C_GEO_PROVINCE",
    "C_GEO_GTYPE",
)


def _schema_name(bind: sa.engine.Connection) -> str | None:
    if bind.dialect.name == "mssql":
        return "dbo"
    if bind.dialect.name == "postgresql":
        return "public"
    return None


def _drop_if_exists(bind: sa.engine.Connection, logical_name: str) -> None:
    """Drop a table if it exists (handles PG lowercasing vs MSSQL names)."""
    insp = sa.inspect(bind)
    schema = _schema_name(bind)
    names = (
        insp.get_table_names(schema=schema) if schema else insp.get_table_names()
    )
    existing = {t.lower(): t for t in names}
    key = logical_name.lower()
    if key not in existing:
        return
    actual = existing[key]
    if schema:
        op.drop_table(actual, schema=schema)
    else:
        op.drop_table(actual)


def upgrade() -> None:
    if context.is_offline_mode():
        return
    bind = op.get_bind()
    for name in _CENSUS_TABLES:
        _drop_if_exists(bind, name)
    _drop_if_exists(bind, "items")


def downgrade() -> None:
    # Intentionally empty: census ORM and item feature were removed from the codebase.
    pass
