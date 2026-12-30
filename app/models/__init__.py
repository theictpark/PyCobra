from __future__ import annotations

from pycobra.entity import CobraEntity, DbSet
from app.models.category import Category, PostCategory
from app.models.post import Post
from app.models.user import User

# Link reverse navigation targets
User.posts.target = Post
Category.posts.target = Post


class AppDbContext(CobraEntity):
    users: DbSet[User]
    posts: DbSet[Post]
    categories: DbSet[Category]
    post_categories: DbSet[PostCategory]


__all__ = ["AppDbContext", "Category", "Post", "PostCategory", "User"]
