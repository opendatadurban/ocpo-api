"""Apply Alembic migrations (equivalent to ``cd src && alembic upgrade head``).

Used at API startup so Windows services (NSSM) and other hosts do not need a separate
migration step. Subprocess + ``cwd=src`` matches CLI behavior regardless of process cwd.
"""

from __future__ import annotations

import logging
import os
import subprocess
import sys

from app.core.config import REPO_ROOT

logger = logging.getLogger(__name__)


def upgrade_head() -> None:
    src = REPO_ROOT / "src"
    ini = src / "alembic.ini"
    if not ini.is_file():
        raise FileNotFoundError(f"alembic.ini not found at {ini}")

    logger.info("Running database migrations (alembic upgrade head)…")
    subprocess.run(
        [sys.executable, "-m", "alembic", "upgrade", "head"],
        cwd=str(src),
        check=True,
        env=os.environ.copy(),
    )
