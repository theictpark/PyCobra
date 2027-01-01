from __future__ import annotations

from pycobra.entity import CobraEntity, DbSet
from app.models.user import PasswordResetToken, Session, User


class AppDbContext(CobraEntity):
    users: DbSet[User]
    password_reset_tokens: DbSet[PasswordResetToken]
    sessions: DbSet[Session]


__all__ = ["AppDbContext", "PasswordResetToken", "Session", "User"]
