from __future__ import annotations

from pycobra.entity import CobraEntity, DbSet
from app.models.users import PasswordResetToken, Session, User
from app.models.user_profile import UserProfile


class AppDbContext(CobraEntity):
    users: DbSet[User]
    password_reset_tokens: DbSet[PasswordResetToken]
    sessions: DbSet[Session]
    user_profiles: DbSet[UserProfile]


__all__ = ["AppDbContext", "PasswordResetToken", "Session", "User", "UserProfile"]
