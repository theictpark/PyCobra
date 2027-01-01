from __future__ import annotations

from typing import Any


class ValidationError(Exception):
    """Raised when an Entity fails field validation."""

    def __init__(self, errors: dict[str, list[str]]) -> None:
        self.errors = errors
        summary = "; ".join(f"{field}: {', '.join(msgs)}" for field, msgs in errors.items())
        super().__init__(f"Validation failed: {summary}")


class Field:
    """EF Core-inspired Data Annotation / Field validator for Entity."""

    def __init__(
        self,
        default: Any = None,
        required: bool = False,
        min_length: int | None = None,
        max_length: int | None = None,
        min_value: int | float | None = None,
        max_value: int | float | None = None,
        unique: bool = False,
    ) -> None:
        self.default = default
        self.required = required
        self.min_length = min_length
        self.max_length = max_length
        self.min_value = min_value
        self.max_value = max_value
        self.unique = unique
        self.name: str = ""

    def __set_name__(self, owner: type[Any], name: str) -> None:
        self.name = name

    def validate(self, value: Any) -> list[str]:
        errors: list[str] = []
        if self.required and (value is None or (isinstance(value, str) and not value.strip())):
            errors.append(f"{self.name} is required.")
            return errors

        if value is None:
            return errors

        if isinstance(value, str):
            if self.min_length is not None and len(value) < self.min_length:
                errors.append(f"{self.name} must be at least {self.min_length} characters.")
            if self.max_length is not None and len(value) > self.max_length:
                errors.append(f"{self.name} must be at most {self.max_length} characters.")

        if isinstance(value, (int, float)):
            if self.min_value is not None and value < self.min_value:
                errors.append(f"{self.name} must be >= {self.min_value}.")
            if self.max_value is not None and value > self.max_value:
                errors.append(f"{self.name} must be <= {self.max_value}.")

        return errors
