from __future__ import annotations

from typing import Any


class ForeignKey:
    """EF Core-inspired navigation property for Many-to-One / Belongs-To."""

    def __init__(self, target: type[Any], foreign_key: str) -> None:
        self.target = target
        self.foreign_key = foreign_key
        self.name: str = ""

    def __set_name__(self, owner: type[Any], name: str) -> None:
        self.name = name

    def __get__(self, instance: Any, owner: type[Any] | None = None) -> Any:
        if instance is None:
            return self
        return instance.__dict__.get(f"_rel_{self.name}")

    def __set__(self, instance: Any, value: Any) -> None:
        instance.__dict__[f"_rel_{self.name}"] = value


class HasMany:
    """EF Core-inspired collection navigation property for One-to-Many."""

    def __init__(self, target: type[Any], foreign_key: str) -> None:
        self.target = target
        self.foreign_key = foreign_key
        self.name: str = ""

    def __set_name__(self, owner: type[Any], name: str) -> None:
        self.name = name

    def __get__(self, instance: Any, owner: type[Any] | None = None) -> list[Any]:
        if instance is None:
            return self  # type: ignore[return-value]
        return instance.__dict__.setdefault(f"_rel_{self.name}", [])

    def __set__(self, instance: Any, value: list[Any]) -> None:
        instance.__dict__[f"_rel_{self.name}"] = value


class ManyToMany:
    """EF Core-inspired Many-to-Many navigation property via a join Entity."""

    def __init__(
        self,
        target: type[Any],
        through: type[Any],
        local_key: str,
        remote_key: str,
    ) -> None:
        self.target = target
        self.through = through
        self.local_key = local_key
        self.remote_key = remote_key
        self.name: str = ""

    def __set_name__(self, owner: type[Any], name: str) -> None:
        self.name = name

    def __get__(self, instance: Any, owner: type[Any] | None = None) -> list[Any]:
        if instance is None:
            return self  # type: ignore[return-value]
        return instance.__dict__.setdefault(f"_rel_{self.name}", [])

    def __set__(self, instance: Any, value: list[Any]) -> None:
        instance.__dict__[f"_rel_{self.name}"] = value
