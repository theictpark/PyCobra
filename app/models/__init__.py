from __future__ import annotations

from pycobra.entity import CobraEntity, DbSet
from app.models.category import Category
from app.models.post import Post
from app.models.user import User

# Link reverse navigation targets



class AppDbContext(CobraEntity):
    users: DbSet[User]
    posts: DbSet[Post]
    categories: DbSet[Category]



__all__ = ["AppDbContext", "Category", "Post", "User"]
