from __future__ import annotations

from pycobra.entity import CobraEntity, DbSet
from app.models.user import User

# Link reverse navigation targets



class AppDbContext(CobraEntity):
    users: DbSet[User]



__all__ = ["AppDbContext", "User"]
