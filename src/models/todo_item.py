"""TodoItem dataclass representing a single todo task."""
from dataclasses import dataclass
from datetime import datetime
from typing import Self


@dataclass
class TodoItem:
    """Represents a single todo task with its state and metadata."""

    id: int
    description: str
    completed: bool = False
    created_at: datetime | None = None

    def __post_init__(self) -> None:
        """Validate fields after initialization."""
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError(f"id must be a positive integer, got {self.id}")

        if not isinstance(self.description, str):
            raise ValueError("description must be a string")

        desc_stripped = self.description.strip()
        if not desc_stripped:
            raise ValueError("description cannot be empty")
        if len(desc_stripped) > 500:
            raise ValueError("description must be 500 characters or less")

        if not isinstance(self.completed, bool):
            raise ValueError("completed must be a boolean")

        if self.created_at is not None and not isinstance(self.created_at, datetime):
            raise ValueError("created_at must be a datetime or None")

    def mark_complete(self) -> Self:
        """Mark this todo as completed."""
        self.completed = True
        return self

    def update_description(self, new_description: str) -> Self:
        """Update the description with validation."""
        desc_stripped = new_description.strip()
        if not desc_stripped:
            raise ValueError("description cannot be empty")
        if len(desc_stripped) > 500:
            raise ValueError("description must be 500 characters or less")
        self.description = desc_stripped
        return self

    def __str__(self) -> str:
        """Return string representation for display."""
        status = "[x]" if self.completed else "[ ]"
        return f"{status} {self.description}"
