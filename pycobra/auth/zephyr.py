from __future__ import annotations

import hashlib
import hmac
import os
import secrets
from http.cookies import SimpleCookie

from pycobra.http.request import Request
from pycobra.http.response import Response

_SECRET = os.getenv("APP_KEY", "pycobra-zephyr-secret-key").encode("utf-8")
_COOKIE_NAME = "zephyr_session"


def hash_password(password: str) -> str:
    """Hash a password using PBKDF2-HMAC-SHA256 with a random salt."""
    salt = secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 100_000)
    return f"{salt}${dk.hex()}"


def verify_password(password: str, stored: str) -> bool:
    """Verify a plaintext password against a stored salt$hash string."""
    if "$" not in stored:
        return False
    salt, expected_hex = stored.split("$", 1)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 100_000)
    return hmac.compare_digest(dk.hex(), expected_hex)


def _sign(value: str) -> str:
    sig = hmac.new(_SECRET, value.encode("utf-8"), hashlib.sha256).hexdigest()
    return f"{value}.{sig}"


def _unsign(token: str) -> str | None:
    if "." not in token:
        return None
    value, sig = token.rsplit(".", 1)
    expected = hmac.new(_SECRET, value.encode("utf-8"), hashlib.sha256).hexdigest()
    if hmac.compare_digest(sig, expected):
        return value
    return None


def set_auth_cookie(response: Response, user_id: str) -> Response:
    token = _sign(user_id)
    response.header("Set-Cookie", f"{_COOKIE_NAME}={token}; Path=/; HttpOnly; SameSite=Lax")
    return response


def clear_auth_cookie(response: Response) -> Response:
    response.header("Set-Cookie", f"{_COOKIE_NAME}=; Path=/; HttpOnly; Max-Age=0; SameSite=Lax")
    return response


def get_auth_user_id(request: Request) -> str | None:
    raw_cookie = request.header("cookie")
    if not raw_cookie:
        return None
    cookie: SimpleCookie[str] = SimpleCookie()
    cookie.load(raw_cookie)
    morsel = cookie.get(_COOKIE_NAME)
    if not morsel:
        return None
    return _unsign(morsel.value)
