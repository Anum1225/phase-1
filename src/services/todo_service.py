"""TodoService provides business logic for managing todo items."""
from datetime import datetime

from src.models.todo_item import TodoItem


class TodoService:
    """Manages todo items with in-memory storage."""

    def __init__(self) -> None:
        """Initialize empty repository."""
        self._todos: dict[int, TodoItem] = {}
        self._next_id: int = 1

    def add(self, description: str) -> TodoItem:
        """Create a new todo item.

        Args:
            description: Non-empty string, max 500 chars.

        Returns:
            The created TodoItem.

        Raises:
            ValueError: If description is invalid.
        """
        if not isinstance(description, str):
            raise ValueError("description must be a string")

        desc_stripped = description.strip()
        if not desc_stripped:
            raise ValueError("description cannot be empty")
        if len(desc_stripped) > 500:
            raise ValueError("description must be 500 characters or less")

        todo = TodoItem(
            id=self._next_id,
            description=desc_stripped,
            completed=False,
            created_at=datetime.now(),
        )
        self._todos[self._next_id] = todo
        self._next_id += 1
        return todo

    def get_all(
        self, filter_completed: bool | None = None
    ) -> list[TodoItem]:
        """Get all todos, optionally filtered by completion status.

        Args:
            filter_completed: If True, return only completed. If False,
                             return only incomplete. If None, return all.

        Returns:
            List of TodoItem (copy of internal list).
        """
        todos = list(self._todos.values())

        if filter_completed is not None:
            todos = [todo for todo in todos if todo.completed == filter_completed]

        return todos

    def get_by_id(self, id: int) -> TodoItem | None:
        """Get a todo by ID.

        Args:
            id: Positive integer ID.

        Returns:
            TodoItem if found, None otherwise.
        """
        if not isinstance(id, int) or id <= 0:
            return None
        return self._todos.get(id)

    def update(self, id: int, description: str) -> TodoItem:
        """Update a todo's description.

        Args:
            id: Positive integer ID of todo to update.
            description: New description, non-empty, max 500 chars.

        Returns:
            The updated TodoItem.

        Raises:
            ValueError: If ID is invalid or todo not found, or description invalid.
        """
        if not isinstance(id, int) or id <= 0:
            raise ValueError(f"invalid ID: {id}")

        todo = self._todos.get(id)
        if todo is None:
            raise ValueError(f"todo not found: {id}")

        todo.update_description(description)
        return todo

    def mark_complete(self, id: int) -> TodoItem:
        """Mark a todo as completed.

        Args:
            id: Positive integer ID of todo to mark complete.

        Returns:
            The completed TodoItem.

        Raises:
            ValueError: If ID is invalid or todo not found.
        """
        if not isinstance(id, int) or id <= 0:
            raise ValueError(f"invalid ID: {id}")

        todo = self._todos.get(id)
        if todo is None:
            raise ValueError(f"todo not found: {id}")

        todo.mark_complete()
        return todo

    def delete(self, id: int) -> bool:
        """Delete a todo by ID.

        Args:
            id: Positive integer ID of todo to delete.

        Returns:
            True if deleted, False if not found.
        """
        if not isinstance(id, int) or id <= 0:
            return False

        if id in self._todos:
            del self._todos[id]
            return True
        return False

    def count(self) -> int:
        """Return total number of todos.

        Returns:
            Count of all todos.
        """
        return len(self._todos)
