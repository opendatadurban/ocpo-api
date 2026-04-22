import secrets
import warnings
from pathlib import Path
from typing import Annotated, Any, Literal
from urllib.parse import quote, quote_plus

from pydantic import (
    AnyUrl,
    BeforeValidator,
    HttpUrl,
    PostgresDsn,
    computed_field,
    model_validator,
)
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing_extensions import Self

# config.py -> app/core -> app -> src -> repository root (contains .env)
REPO_ROOT = Path(__file__).resolve().parent.parent.parent.parent
_ENV_FILE = REPO_ROOT / ".env"


def parse_cors(v: Any) -> list[str] | str:
    if isinstance(v, str) and not v.startswith("["):
        return [i.strip() for i in v.split(",")]
    elif isinstance(v, list | str):
        return v
    raise ValueError(v)


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        # Resolve from this file so loading works regardless of cwd (e.g. uvicorn from repo root).
        env_file=str(_ENV_FILE),
        env_ignore_empty=True,
        extra="ignore",
    )
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = secrets.token_urlsafe(32)
    # 60 minutes * 24 hours * 8 days = 8 days
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8
    FRONTEND_HOST: str = "http://localhost:5173"
    ENVIRONMENT: Literal["local", "staging", "production"] = "local"

    BACKEND_CORS_ORIGINS: Annotated[list[AnyUrl] | str, BeforeValidator(parse_cors)] = (
        []
    )

    @computed_field  # type: ignore[prop-decorator]
    @property
    def all_cors_origins(self) -> list[str]:
        return [str(origin).rstrip("/") for origin in self.BACKEND_CORS_ORIGINS] + [
            self.FRONTEND_HOST
        ]

    PROJECT_NAME: str = "OCL API"
    SENTRY_DSN: HttpUrl | None = None

    #: **mssql** (default): SQL Server via ODBC + aioodbc. **postgresql**: asyncpg.
    DATABASE_BACKEND: Literal["mssql", "postgresql"] = "mssql"

    # --- Microsoft SQL Server (async: mssql+aioodbc) ---
    MSSQL_SERVER: str = ""
    MSSQL_PORT: int = 1433
    MSSQL_USER: str = ""
    MSSQL_PASSWORD: str = ""
    MSSQL_DB: str = ""
    #: Installed ODBC driver name (must match `odbcinst -q -d` on the host or container).
    MSSQL_ODBC_DRIVER: str = "ODBC Driver 18 for SQL Server"
    #: Maps to `TrustServerCertificate=yes` in the ODBC string (typical for dev/self-signed).
    MSSQL_TRUST_SERVER_CERTIFICATE: bool = True

    # --- PostgreSQL (async: postgresql+asyncpg) ---
    POSTGRES_SERVER: str = ""
    POSTGRES_PORT: int = 5432
    POSTGRES_USER: str = ""
    POSTGRES_PASSWORD: str = ""
    POSTGRES_DB: str = ""

    def _mssql_async_url(self) -> str:
        user = quote_plus(self.MSSQL_USER)
        password = quote_plus(self.MSSQL_PASSWORD)
        driver = quote_plus(self.MSSQL_ODBC_DRIVER)
        db_in_path = quote(self.MSSQL_DB, safe="") if self.MSSQL_DB else ""
        trust = "yes" if self.MSSQL_TRUST_SERVER_CERTIFICATE else "no"
        return (
            f"mssql+aioodbc://{user}:{password}@{self.MSSQL_SERVER}:{self.MSSQL_PORT}/"
            f"{db_in_path}?driver={driver}&TrustServerCertificate={trust}"
        )

    @computed_field  # type: ignore[prop-decorator]
    @property
    def SQLALCHEMY_DATABASE_URI(self) -> str:
        if self.DATABASE_BACKEND == "mssql":
            return self._mssql_async_url()
        return str(
            PostgresDsn.build(
                scheme="postgresql+asyncpg",
                username=self.POSTGRES_USER,
                password=self.POSTGRES_PASSWORD,
                host=self.POSTGRES_SERVER,
                port=self.POSTGRES_PORT,
                path=self.POSTGRES_DB,
            )
        )

    # TODO: update type to EmailStr when sqlmodel supports it
    EMAIL_TEST_USER: str = "test@example.com"
    # TODO: update type to EmailStr when sqlmodel supports it
    FIRST_SUPERUSER: str = "testsuper@example.com"
    FIRST_SUPERUSER_PASSWORD: str = "superpassword"

    def _check_default_secret(self, var_name: str, value: str | None) -> None:
        if value == "changethis":
            message = (
                f'The value of {var_name} is "changethis", '
                "for security, please change it, at least for deployments."
            )
            if self.ENVIRONMENT == "local":
                warnings.warn(message, stacklevel=1)
            else:
                raise ValueError(message)

    @model_validator(mode="after")
    def _validate_backend_settings(self) -> Self:
        if self.DATABASE_BACKEND == "mssql":
            missing = [
                name
                for name, value in (
                    ("MSSQL_SERVER", self.MSSQL_SERVER),
                    ("MSSQL_USER", self.MSSQL_USER),
                    ("MSSQL_DB", self.MSSQL_DB),
                )
                if not value
            ]
            if missing:
                raise ValueError(
                    "Microsoft SQL Server is selected (DATABASE_BACKEND=mssql) but required "
                    f"settings are empty: {', '.join(missing)}"
                )
        elif self.DATABASE_BACKEND == "postgresql":
            missing = [
                name
                for name, value in (
                    ("POSTGRES_SERVER", self.POSTGRES_SERVER),
                    ("POSTGRES_USER", self.POSTGRES_USER),
                    ("POSTGRES_DB", self.POSTGRES_DB),
                )
                if not value
            ]
            if missing:
                raise ValueError(
                    "PostgreSQL is selected (DATABASE_BACKEND=postgresql) but required "
                    f"settings are empty: {', '.join(missing)}"
                )
        return self

    @model_validator(mode="after")
    def _enforce_non_default_secrets(self) -> Self:
        self._check_default_secret("SECRET_KEY", self.SECRET_KEY)
        if self.DATABASE_BACKEND == "mssql":
            self._check_default_secret("MSSQL_PASSWORD", self.MSSQL_PASSWORD)
        elif self.DATABASE_BACKEND == "postgresql":
            self._check_default_secret("POSTGRES_PASSWORD", self.POSTGRES_PASSWORD)
        self._check_default_secret(
            "FIRST_SUPERUSER_PASSWORD", self.FIRST_SUPERUSER_PASSWORD
        )

        return self


settings = Settings()  # type: ignore
