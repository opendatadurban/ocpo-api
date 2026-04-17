# Running the API on Windows with NSSM

This guide documents how to install and configure **ocpo-api** as a Windows service using [NSSM](https://nssm.cc/) (the Non-Sucking Service Manager). It is intended for operations handover and production-style installs on a Windows host (no Docker).

## Prerequisites

- Windows Server or Windows 10/11 with administrator rights to install and manage services
- Python **3.12** and a **virtual environment** at `<repo>\venv` (or adjust paths below)
- Repository cloned to a fixed path, e.g. `C:\path\to\ocpo-api`
- **`.env`** at the **repository root** (same folder as `src\`), with at least `PROJECT_NAME`, `SECRET_KEY`, database settings, and `FIRST_SUPERUSER` / `FIRST_SUPERUSER_PASSWORD` as described in the main README and `.env.example`
- Database reachable from the host (PostgreSQL), or SQLite with `DATABASE_BACKEND=sqlite` and `SQLITE_DATABASE_PATH` set as needed

The application resolves `.env` and (for relative SQLite paths) the database file relative to the **repository root**, not the service’s current directory, so the API behaves correctly even when the Windows service runs with an unexpected working directory (e.g. `System32`).

On startup, the app runs **Alembic migrations** (`alembic upgrade head`) before accepting traffic, so you do not need a separate scheduled migration job for normal upgrades—only ensure the service account can read the repo and write the SQLite file if you use SQLite.

## Why use a batch file (`run_api.bat`)

NSSM runs an executable with optional arguments. For this FastAPI app it is easier and more reliable to point NSSM at a **wrapper batch script** than to inline all environment needs:

1. **`cd` to the repository root** so relative assumptions in tooling stay predictable.
2. **`PYTHONPATH`** must include the `src` directory so Python can import the `app` package (`import app.main`). Without this, `uvicorn app.main:app` fails with import errors when the service’s default environment does not match an interactive shell.
3. **Explicit `python.exe`** from the project virtual environment avoids picking up a different Python from `PATH`.

A minimal pattern (adjust **all paths** to your server):

```bat
@echo off
cd /d C:\path\to\ocpo-api

set PYTHONPATH=C:\path\to\ocpo-api\src

C:\path\to\ocpo-api\venv\Scripts\python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 2
```

**Optional portability:** you can anchor the batch file to its own folder so it still works if the repo is moved, as long as `run_api.bat` lives in the repository root:

```bat
@echo off
cd /d "%~dp0"
set PYTHONPATH=%~dp0src
"%~dp0venv\Scripts\python.exe" -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 2
```

**SQLite note:** use **one** worker (`--workers 1`) if `DATABASE_BACKEND=sqlite`, because SQLite has limited concurrent write access across multiple processes.

**PostgreSQL:** multiple workers are fine if your workload needs them; tune `--workers` to CPU and load.

The repository may include an example `run_api.bat` at the root; replace placeholder paths with your deployment paths before use in production.

## Install NSSM

1. Download NSSM from [https://nssm.cc/download](https://nssm.cc/download) (choose the build matching your OS architecture, usually 64-bit).
2. Extract `nssm.exe` to a folder on the server, e.g. `C:\tools\nssm\win64\nssm.exe`.
3. Run the NSSM GUI **as Administrator**, or use the CLI from an elevated command prompt.

## Configure the Windows service

### Using the NSSM GUI

1. Run: `nssm install ocpo-api` (or another service name).
2. **Application** tab:
   - **Path:** `C:\Windows\System32\cmd.exe`
   - **Startup directory:** `C:\path\to\ocpo-api` (repository root; optional if `run_api.bat` already `cd`s there)
   - **Arguments:** `/c C:\path\to\ocpo-api\run_api.bat`
3. **Details** tab: set **Display name** and **Description** as appropriate for operators.
4. **Log on** tab: choose a service account that can read the repo, read `.env`, and access the database (and write the SQLite file if used).
5. **I/O** tab (recommended): redirect **stdout** and **stderr** to log files under e.g. `C:\path\to\ocpo-api\logs\` so failures are visible when the console is not attached.
6. **Exit actions** tab: configure restart on failure if desired.
7. Click **Install service**, then start the service from `services.msc` or `nssm start ocpo-api`.

### Using the CLI (example)

Adjust paths and service name. Run from an elevated prompt:

```text
nssm install ocpo-api C:\Windows\System32\cmd.exe /c C:\path\to\ocpo-api\run_api.bat
nssm set ocpo-api AppDirectory C:\path\to\ocpo-api
nssm start ocpo-api
```

Add file logging via `nssm set` if you use the I/O redirection options (see NSSM documentation for `AppStdout` / `AppStderr`).

## Firewall

Allow inbound TCP on the port Uvicorn uses (e.g. **8000**) if clients reach the host from other machines:

```text
netsh advfirewall firewall add rule name="ocpo-api" dir=in action=allow protocol=tcp localport=8000
```

Change the port in `run_api.bat` and in any reverse proxy configuration if you standardize on another port (e.g. 443 behind IIS or another proxy).

## Verify the deployment

- **Service:** In `services.msc`, confirm the service is **Running**.
- **Health:** Open `http://localhost:8000/api/v1/utils/health-check/` (or your configured host/port and API prefix from `API_V1_STR`).
- **Docs:** `http://localhost:8000/docs` if enabled.

## Troubleshooting

| Symptom | Things to check |
|--------|------------------|
| Import error for `app` | `PYTHONPATH` must include `...\ocpo-api\src`; confirm `run_api.bat` sets it. |
| Wrong or empty config | `.env` must exist at **repository root**; see `config.py` (`REPO_ROOT` / `.env` resolution). |
| `no such table` / SQLite in wrong place | Relative `SQLITE_DATABASE_PATH` is under repo root; use an absolute path if the DB must live elsewhere. Migrations run at startup; check logs for Alembic errors. |
| Service stops immediately | Check NSSM **I/O** logs or Windows Event Viewer; run `run_api.bat` manually in `cmd` to see stderr. |
| Permission errors | Grant the service account read/write to the repo, `.env`, and SQLite path (if applicable). |

## Handover checklist

- [ ] Repository path and `run_api.bat` paths updated for this environment (or portable `%~dp0` version in use).
- [ ] `venv` installed (`pip install -r requirements.txt`) under the same paths referenced in `run_api.bat`.
- [ ] `.env` present at repo root; secrets not committed to git.
- [ ] NSSM service name, log paths, and restart policy documented for the operations team.
- [ ] Firewall and (if any) reverse proxy / TLS termination documented separately.
- [ ] Backup strategy for PostgreSQL or the SQLite file, and restore drill if required.

## References

- NSSM: [https://nssm.cc/](https://nssm.cc/)
- Uvicorn deployment: [https://www.uvicorn.org/deployment/](https://www.uvicorn.org/deployment/)
- Project README: `README.md` in the repository root
