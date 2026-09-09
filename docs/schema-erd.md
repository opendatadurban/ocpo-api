# Database Schema & ERD

SQLAlchemy 2.0 models against **MSSQL** (default) or **PostgreSQL**. Migrations via Alembic.

**Source of truth:** `src/app/models/db/`

---

## ERD Overview

```
┌─────────────────────┐
│       users         │   (standalone — auth)
│─────────────────────│
│ PK id (UUID)        │
│ UQ email            │
│    is_active        │
│    is_superuser     │
│    full_name        │
│    hashed_password  │
└─────────────────────┘


┌──────────────────────────────────┐
│         csd_suppliers            │
│──────────────────────────────────│
│ PK supplier_number               │
│    supplier_type                 │
│    supplier_name                 │
│    csd_supplier_number           │
│    bank_acct_num                 │
│    csd_supplier_number_source    │
└───────────────┬──────────────────┘
                │
       ┌────────┼────────────────────────┐
       │ 1:N    │ 1:N                    │ 1:N
       ▼        ▼                        ▼
┌──────────────┐  ┌─────────────────────┐  ┌──────────────────┐
│  directors   │  │supplier_bank_accounts│  │    bas_spend     │
│──────────────│  │─────────────────────│  │──────────────────│
│ PK id (UUID) │  │ PK supplier_number  │  │ PK id (UUID)     │
│ FK supplier_ │  │ PK bank_account_id  │  │ FK supplier_     │
│    number    │  │    is_preferred_…   │  │    number        │
│    …         │  │    …                │  │    …             │
└──────────────┘  └─────────────────────┘  └──────────────────┘
```

### Mermaid ERD

```mermaid
erDiagram
    users {
        uuid id PK
        string email UK
        boolean is_active
        boolean is_superuser
        string full_name
        string hashed_password
    }

    csd_suppliers {
        string supplier_number PK
        string supplier_type
        string supplier_name
        string csd_supplier_number
        string bank_acct_num
        string csd_supplier_number_source
    }

    directors {
        uuid id PK
        string supplier_number FK
        string director_id_type
        string identification_number
        string director_name
        string director_surname
        string director_gender
        string ethnic_group_code
        numeric ownership_percentage
        string supplier_name
        string email
        string cellphone_number
        string website_address
        boolean government_employee
    }

    supplier_bank_accounts {
        string supplier_number PK_FK
        string bank_account_id PK
        boolean is_preferred_account
        boolean is_active
        boolean is_foreign_bank_account
        string account_holder
        string bank_account_type_code
        string bank_name
        string bank_code
        string branch_name
        string branch_number
        string account_number
    }

    bas_spend {
        uuid id PK
        string supplier_number FK
        string dept_code
        string post_month
        numeric total_trans_amount
        string disbursement_date
        string disbursement_post_date
        string fiscal_year
        string fiscal_period
        string item_parent_lvl3_descr
    }

    csd_suppliers ||--o{ directors : "has"
    csd_suppliers ||--o{ supplier_bank_accounts : "has"
    csd_suppliers ||--o{ bas_spend : "has"
```

---

## Relationships

| Parent | Child | Cardinality | FK | On delete |
|--------|-------|-------------|-----|-----------|
| `csd_suppliers` | `directors` | 1:N | `directors.supplier_number` | CASCADE |
| `csd_suppliers` | `supplier_bank_accounts` | 1:N | `supplier_bank_accounts.supplier_number` | CASCADE |
| `csd_suppliers` | `bas_spend` | 1:N | `bas_spend.supplier_number` | CASCADE |

- `users` has no foreign keys to/from CSD tables.
- No 1:1 or M:N relationships.
- No database enums.

---

## Tables

### `users` — `UserInDb`

Auth / application users. Standalone from CSD data.

| Column | Type | Constraints | Default |
|--------|------|-------------|---------|
| `id` | `Uuid` | PK | `uuid4` |
| `email` | `String(255)` | NOT NULL, UNIQUE, indexed | — |
| `is_active` | `Boolean` | NOT NULL | `True` |
| `is_superuser` | `Boolean` | NOT NULL | `False` |
| `full_name` | `String(255)` | nullable | — |
| `hashed_password` | `String` | NOT NULL | — |

**Indexes:** `ix_users_email` (unique on `email`)

**Model:** `src/app/models/db/users.py`

---

### `csd_suppliers` — `CsdSupplierInDb`

Central Supplier Database (CSD) supplier master.

| Column | Type | Constraints | Default |
|--------|------|-------------|---------|
| `supplier_number` | `String(64)` | PK | — |
| `supplier_type` | `String(64)` | nullable | — |
| `supplier_name` | `String(512)` | nullable | — |
| `csd_supplier_number` | `String(128)` | nullable | — |
| `bank_acct_num` | `String(128)` | nullable | — |
| `csd_supplier_number_source` | `String(128)` | nullable | — |

**ORM relationships:** `directors`, `bank_accounts`, `bas_spend`

**Model:** `src/app/models/db/suppliers_csd.py`

---

### `directors` — `DirectorInDb`

Director / ownership disclosure linked to a CSD supplier.

| Column | Type | Constraints | Default |
|--------|------|-------------|---------|
| `id` | `Uuid` | PK | `uuid4` |
| `supplier_number` | `String(64)` | NOT NULL, FK → `csd_suppliers.supplier_number` ON DELETE CASCADE, indexed | — |
| `director_id_type` | `String(64)` | nullable | — |
| `identification_number` | `String(128)` | nullable, indexed | — |
| `director_name` | `String(255)` | nullable | — |
| `director_surname` | `String(255)` | nullable | — |
| `director_gender` | `String(32)` | nullable | — |
| `ethnic_group_code` | `String(32)` | nullable | — |
| `ownership_percentage` | `Numeric(7, 4)` | nullable | — |
| `supplier_name` | `String(512)` | nullable | — |
| `email` | `String(255)` | nullable | — |
| `cellphone_number` | `String(64)` | nullable | — |
| `website_address` | `String(512)` | nullable | — |
| `government_employee` | `Boolean` | NOT NULL | `False` |

**Indexes:**
- `ix_directors_supplier_number`
- `ix_directors_identification_number`

---

### `supplier_bank_accounts` — `SupplierBankAccountInDb`

Bank account details for a CSD supplier.

| Column | Type | Constraints | Default |
|--------|------|-------------|---------|
| `supplier_number` | `String(64)` | composite PK, FK → `csd_suppliers.supplier_number` ON DELETE CASCADE | — |
| `bank_account_id` | `String(128)` | composite PK | — |
| `is_preferred_account` | `Boolean` | NOT NULL | `False` |
| `is_active` | `Boolean` | NOT NULL | `True` |
| `is_foreign_bank_account` | `Boolean` | NOT NULL | `False` |
| `account_holder` | `String(512)` | nullable | — |
| `bank_account_type_code` | `String(64)` | nullable | — |
| `bank_name` | `String(255)` | nullable | — |
| `bank_code` | `String(64)` | nullable | — |
| `branch_name` | `String(255)` | nullable | — |
| `branch_number` | `String(64)` | nullable | — |
| `account_number` | `String(128)` | nullable | — |

**Primary key:** `(supplier_number, bank_account_id)`

---

### `bas_spend` — `BasSpendInDb`

BAS spend lines linked to a CSD supplier.

| Column | Type | Constraints | Default |
|--------|------|-------------|---------|
| `id` | `Uuid` | PK | `uuid4` |
| `supplier_number` | `String(64)` | NOT NULL, FK → `csd_suppliers.supplier_number` ON DELETE CASCADE, indexed | — |
| `dept_code` | `String(64)` | nullable | — |
| `post_month` | `String(32)` | nullable | — |
| `total_trans_amount` | `Numeric(18, 2)` | nullable | — |
| `disbursement_date` | `String(64)` | nullable | — |
| `disbursement_post_date` | `String(64)` | nullable | — |
| `fiscal_year` | `String(16)` | nullable | — |
| `fiscal_period` | `String(16)` | nullable | — |
| `item_parent_lvl3_descr` | `String(512)` | nullable | — |

**Indexes:** `ix_bas_spend_supplier_number`

---

## Indexes summary

| Index | Table | Columns | Unique |
|-------|--------|---------|--------|
| `ix_users_email` | `users` | `email` | yes |
| `ix_directors_supplier_number` | `directors` | `supplier_number` | no |
| `ix_directors_identification_number` | `directors` | `identification_number` | no |
| `ix_bas_spend_supplier_number` | `bas_spend` | `supplier_number` | no |

Primary keys also imply unique indexes on each table’s PK columns.

---

## File map

| Role | Path |
|------|------|
| ORM base | `src/app/models/db/base.py` |
| User model | `src/app/models/db/users.py` |
| CSD models | `src/app/models/db/suppliers_csd.py` |
| Alembic env | `src/app/alembic/env.py` |
| Migrations | `src/app/alembic/versions/` |

### Key migrations

| Revision | Change |
|----------|--------|
| `90deb8c510f7` | Create `users` |
| `f2496a93e2ed` | Add `users.is_active`, `is_superuser` |
| `b3c4d5e6f7a8` | Create `csd_suppliers`, `directors`, `supplier_bank_accounts` |
| `d5e6f7a8b0c1` | Index on `directors.identification_number` |
| `e6f7a8b0c1d2` | Create `bas_spend` |
| `a8b9c0d1e2f3` | Drop legacy census / `items` tables (**current head**) |
