"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com).

Password hashing and signed, expiring auth tokens (stdlib only, offline).
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import secrets
import time

_PEPPER_ROUNDS = 120_000


def hash_password(password: str, *, salt: str | None = None) -> str:
    """Return a ``salt$hash`` PBKDF2 string for ``password``."""

    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt.encode(), _PEPPER_ROUNDS
    )
    return f"{salt}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    """Constant-time check of ``password`` against a stored hash."""

    try:
        salt, _ = stored.split("$", 1)
    except ValueError:
        return False
    return hmac.compare_digest(hash_password(password, salt=salt), stored)


def _b64encode(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()


def _b64decode(data: str) -> bytes:
    padding = "=" * (-len(data) % 4)
    return base64.urlsafe_b64decode(data + padding)


def create_token(subject: str, *, secret: str, ttl_seconds: int) -> str:
    """Create a signed ``payload.signature`` token for ``subject``."""

    payload = {"sub": subject, "exp": int(time.time()) + ttl_seconds}
    body = _b64encode(json.dumps(payload, separators=(",", ":")).encode())
    signature = hmac.new(secret.encode(), body.encode(), hashlib.sha256).digest()
    return f"{body}.{_b64encode(signature)}"


def verify_token(token: str, *, secret: str) -> str | None:
    """Return the subject if ``token`` is valid and unexpired, else ``None``."""

    try:
        body, signature = token.split(".", 1)
    except ValueError:
        return None
    expected = hmac.new(secret.encode(), body.encode(), hashlib.sha256).digest()
    try:
        if not hmac.compare_digest(_b64decode(signature), expected):
            return None
        payload = json.loads(_b64decode(body))
    except (ValueError, json.JSONDecodeError):
        return None
    if int(payload.get("exp", 0)) < int(time.time()):
        return None
    subject = payload.get("sub")
    return subject if isinstance(subject, str) else None
