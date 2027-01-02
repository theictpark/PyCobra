from __future__ import annotations

from datetime import datetime
from pycobra.entity import Entity, Field, ForeignKey, timestamps


class User(Entity):
    name: str = Field(required=True, min_length=2, max_length=255)
    email: str = Field(required=True, max_length=255, unique=True)
    email_verified_at: datetime | None = Field(required=False)
    password: str = Field(required=True, min_length=6, max_length=255)
    is_admin: bool = Field(default=False, required=False)
    is_active: bool = Field(default=True, required=False)
    remember_token: str | None = Field(required=False, max_length=100)

    timestamps()


class PasswordResetToken(Entity):
    __tablename__ = "password_reset_tokens"

    email: str = Field(required=True, max_length=255, unique=True)
    token: str = Field(required=True, max_length=255)
    created_at: datetime | None = Field(required=False)


class Session(Entity):
    __tablename__ = "sessions"

    user_id: str | None = Field(required=False, max_length=36)
    user: User | None = ForeignKey(User, "user_id")
    ip_address: str | None = Field(required=False, max_length=45)
    user_agent: str | None = Field(required=False)
    payload: str = Field(required=True)
    last_activity: int = Field(default=0, required=False)
