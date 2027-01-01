from __future__ import annotations

from datetime import datetime
from pycobra.entity import Entity, Field, timestamps


class Category(Entity):
    name: str = Field(required=True, min_length=2, max_length=100, unique=True)
    slug: str = Field(required=True, min_length=2, max_length=120, unique=True)
    description: str | None = Field(required=False, max_length=1000)
    sort_order: int = Field(required=False, min_value=0, max_value=10000)
    discount_rate: float = Field(required=False, min_value=0.0, max_value=100.0)
    is_active: bool = Field(required=False)
    published_at: datetime | None = Field(required=False)
    metadata: dict | None = Field(required=False)
    tags: list | None = Field(required=False)

    timestamps()
