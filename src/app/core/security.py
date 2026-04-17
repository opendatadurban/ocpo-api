from datetime import datetime, timedelta, timezone
from typing import Any

import bcrypt
import jwt
from app.core.config import settings

# bcrypt only uses the first 72 bytes of the UTF-8 password.
_BCRYPT_MAX_BYTES = 72


def _password_bytes_for_bcrypt(password: str) -> bytes:
    data = password.encode("utf-8")
    if len(data) > _BCRYPT_MAX_BYTES:
        return data[:_BCRYPT_MAX_BYTES]
    return data


ALGORITHM = "HS256"


def create_access_token(subject: str | Any, expires_delta: timedelta) -> str:
    expire = datetime.now(timezone.utc) + expires_delta
    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(
        to_encode, settings.SECRET_KEY, algorithm=ALGORITHM
    )
    return encoded_jwt


def verify_password(plain_password: str, hashed_password: str) -> bool:
    pw = _password_bytes_for_bcrypt(plain_password)
    digest = (
        hashed_password.encode("utf-8")
        if isinstance(hashed_password, str)
        else hashed_password
    )
    return bcrypt.checkpw(pw, digest)


def get_password_hash(password: str) -> str:
    pw = _password_bytes_for_bcrypt(password)
    return bcrypt.hashpw(pw, bcrypt.gensalt()).decode("utf-8")
