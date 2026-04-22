# OCL FastAPI Template

## Technology Stack

- ⚡ [**FastAPI**](https://fastapi.tiangolo.com) 
    - 🧰 [SQLAlchemy V2](https://docs.sqlalchemy.org/en/20/) for the Python SQL database interactions (ORM).
    - 🔍 [Pydantic](https://docs.pydantic.dev), used by FastAPI, for the data validation and settings management.
    - 💾 [Microsoft SQL Server](https://www.microsoft.com/sql-server) as the primary SQL database (async access via [ODBC](https://learn.microsoft.com/sql/connect/odbc/) and [aioodbc](https://github.com/aio-libs/aioodbc)). PostgreSQL is still supported as an optional backend via `DATABASE_BACKEND=postgresql` in `.env`.
    - 🔐 JWT Authentication - JSON Web Token based authentication
- 🐋 [Docker Compose](https://www.docker.com) for optional containerized development and builds (the app can also be run directly on the host; see below)
- ✅ Tests with [Pytest](https://pytest.org).
- 🏭 CI (continuous integration) and CD (continuous deployment) based on GitHub Actions.

## ✨ Features

- User authentication with JWT tokens
- Role-based access control (superuser and regular users)
- Full CRUD operations for users
- Secure password hashing
- Email uniqueness validation
- Self-service user management
- Administrative user management
- Item ownership and permissions
- Async database operations
- Input validation and error handling

## Configure

You can then update configs in the `.env` files to customize your configurations.

Before deploying it, make sure you change at least the values for:

- `MSSQL_PASSWORD` (or `POSTGRES_PASSWORD` if you use `DATABASE_BACKEND=postgresql`)

You can (and should) pass these as environment variables from secrets

## Running without Docker

You can run the API and Alembic on your machine with a **SQL Server** instance you provide (local install, managed Azure SQL / AWS RDS, or the SQL Server container in Docker). To use **PostgreSQL** instead, set `DATABASE_BACKEND=postgresql` and the `POSTGRES_*` variables in `.env`.

### Prerequisites

- Python 3.12
- **Microsoft SQL Server** reachable from the host, and the **[ODBC Driver 18 for SQL Server](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server)** installed (Windows: driver from Microsoft; Linux: `msodbcsql18` + `unixodbc`, as in the application `Dockerfile`)
- An **empty database** whose name matches `MSSQL_DB` in `.env` (e.g. `ocpo`); create it once in SQL Server Management Studio, `sqlcmd`, or the Azure portal before running Alembic

### Python environment

From the repository root:

```shell
python -m venv .venv
```

Activate the virtual environment:

- Linux or macOS: `source .venv/bin/activate`
- Windows (PowerShell): `.venv\Scripts\Activate.ps1`

Install dependencies:

```shell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

The second requirements file is optional for running the API alone; include it for tests, linting, and other dev tooling.

### Database and `.env`

Create an empty database (e.g. `ocpo`) for the application. Copy `.env.example` to `.env` at the **repository root** and set at least `MSSQL_SERVER`, `MSSQL_USER`, `MSSQL_PASSWORD`, `MSSQL_DB`, `SECRET_KEY`, `FIRST_SUPERUSER`, and `FIRST_SUPERUSER_PASSWORD` as described in [Configure](#configure) (or the `POSTGRES_*` fields if you use PostgreSQL).

For SQL Server on the same machine using the default port, use `MSSQL_SERVER=localhost` and `MSSQL_PORT=1433`. The Docker Compose dev service maps the engine to **localhost:8081** (see `compose.yaml`).

Settings load the root `.env` when commands are run with a working directory of `src` (see `app/core/config.py`).

### Migrations and API server

Alembic and Uvicorn expect the working directory to be `src` so the `app` package and `alembic.ini` resolve correctly (this mirrors the layout under `/usr/src` in the container).

```shell
cd src
alembic upgrade head
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Then open the interactive docs at `http://localhost:8000/docs` (ReDoc: `http://localhost:8000/redoc`).

### Seeding dummy CSD data (optional)

Reference data for the CSD supplier tables lives in **`data/seed_dummy_csd.json`** at the repository root. It contains 100 rows each for `csd_suppliers`, `directors`, `supplier_bank_accounts`, and `bas_spend`, using the same field names as the SQLAlchemy models (`snake_case`). Load order is built into the file: parent `supplier_number` values are shared across child rows.

After `alembic upgrade head`, with `.env` pointing at the same database the API uses, run from **`src`**:

```shell
cd src
python -m app.scripts.seed_dummy_csd_data
```

By default the script finds `data/seed_dummy_csd.json` at the repository root (the layout next to `src/`). To use another file:

```shell
python -m app.scripts.seed_dummy_csd_data path/to/your.json
```

The script is intended for an **empty** dev database (or tables without conflicting primary keys). Running it again against the same rows will fail with a duplicate key error.

**PostgreSQL legacy bulk load:** `src/app/seed_db.py` is an older helper that expects PostgreSQL `COPY` SQL and `DATABASE_BACKEND=postgresql`; it is not used for the JSON file above. See the docstring in that file if you need that path.

To install and configure **ocpo-api** as a Windows service using NSSM, see [docs/nssm-windows-service.md](docs/nssm-windows-service.md).

### Hybrid: SQL Server in Docker, API on the host

If you want Docker only for the database, start the dev database service and leave the API on the host:

```shell
docker compose --profile dev up db-dev -d
```

With the default port mapping in `compose.yaml`, SQL Server listens on the host at `localhost:8081` (container port 1433). Point `.env` at it with `MSSQL_SERVER=localhost`, `MSSQL_PORT=8081`, and the same `MSSQL_USER`, `MSSQL_PASSWORD`, and `MSSQL_DB` as in your Compose / `.env` (typically `MSSQL_USER=sa` for the dev image). Create the target database in that instance if it does not exist, then run the Python steps above from `src`.

### Tests without Docker

With `requirements-dev.txt` installed and SQL Server reachable using the connection details in `.env`, from `src` run:

```shell
cd src
python -m pytest
```

The test suite configures the engine from the same `settings` as the app and, for the session-scoped engine fixture, drops and recreates tables in that database. Use a **dedicated** database (for example a separate `MSSQL_DB` in `.env` while testing) or keep using `./scripts/test-local.sh`, which runs tests against an isolated Compose profile with a SQL Server sidecar.

### Windows service (NSSM)

To run the API as a Windows service with [NSSM](https://nssm.cc/) (including use of the repository `run_api.bat` wrapper for `PYTHONPATH` and the virtualenv), see [docs/nssm-windows-service.md](docs/nssm-windows-service.md).

## 🐋 Running with Docker

After you set `MSSQL_*` in `.env` (including a strong `MSSQL_PASSWORD` for the SQL Server `sa` account), **create the database** named in `MSSQL_DB` once (for example `CREATE DATABASE ocpo;` in SSMS or `sqlcmd`) before the API container runs migrations.

Start the stack with Docker Compose:
```shell
./scripts/dev-local.sh
```

That script builds images, starts SQL Server, applies migrations, and runs the API (see `scripts/dev-local.sh` for details). The image includes `data/seed_dummy_csd.json` under `/usr/src/data/`; to load it, run `python -m app.scripts.seed_dummy_csd_data` from **`/usr/src`** inside the API container (or use your local checkout as in [Seeding dummy CSD data](#seeding-dummy-csd-data-optional)).

## 🧪 Testing

### Running Tests

Execute the test suite:
```shell
./scripts/test-local.sh
```

This will:
- Set up a test database
- Run the pytest suite

### Test Coverage

The project includes:
- Unit tests for CRUD operations
- Integration tests for API endpoints
- Fixture-based test setup
- Transaction rollback for test isolation
- Async test support

## 📚 API Documentation

Once running, access the interactive API documentation at:

- Without Docker (Uvicorn on port 8000 as above): Swagger UI at `http://localhost:8000/docs`, ReDoc at `http://localhost:8000/redoc`
- With Docker Compose: use the host port mapped to the API container in `compose.yaml` (for example `8085` → `http://localhost:8085/docs`)


## 📁 Project Structure
```shell
.
├── data/
│   └── seed_dummy_csd.json   # Optional dummy rows for CSD-related tables (see Seeding)
├── Dockerfile           # Main Dockerfile for the application
├── Dockerfile.base      # Base Dockerfile for common dependencies
├── README.md           # Project documentation
├── compose.yaml        # Docker Compose configuration
├── development.md      # Development guidelines and setup
├── requirements-dev.txt # Development dependencies
├── requirements.txt    # Production dependencies
├── scripts/           # Utility scripts
│   ├── create_alembic_revision.sh  # Database migration script
│   ├── dev-local.sh               # Local development startup
│   └── test-local.sh             # Test execution script
└── src/               # Source code root
    ├── alembic.ini    # Alembic configuration
    └── app/           # Main application package
        ├── scripts/ # One-off utilities (e.g. seed_dummy_csd_data)
        ├── alembic/   # Database migrations
        │   ├── README
        │   ├── env.py
        │   ├── script.py.mako
        │   └── versions/
        ├── api/       # API layer
        │   ├── deps.py           # FastAPI dependencies
        │   ├── main.py          # API configuration
        │   └── routes/         # API endpoints
        │       ├── login.py    # Authentication endpoints
        │       ├── users.py    # User endpoints
        │       └── utils.py    # Route utilities
        ├── core/      # Core functionality
        │   ├── config.py      # Application configuration
        │   ├── db.py         # Database connection
        │   └── security.py   # Security utilities
        ├── crud/      # Database operations
        │   ├── base.py      # Base CRUD operations
        │   └── users.py     # User CRUD operations
        ├── main.py    # Application entry point
        ├── models/    # Data models
        │   ├── api/         # API models (Pydantic)
        │   │   ├── generic.py
        │   │   └── users.py
        │   └── db/          # Database models (SQLAlchemy)
        │       ├── base.py
        │       └── users.py
        ├── pytest.ini  # Pytest configuration
        ├── tests/      # Test suite
        │   ├── api/          # API tests
        │   │   └── routes/
        │   │       ├── test_login.py
        │   │       └── test_users.py
        │   ├── conftest.py   # Test fixtures
        │   ├── crud/         # CRUD tests
        │   │   └── test_user.py
        │   └── utils/        # Test utilities
        │       ├── user.py
        │       └── utils.py
        └── utils.py    # General utilities
```