"""Unit tests for TodoService."""
import pytest
from datetime import datetime
from src.services.todo_service import TodoService
from src.models.todo_item import TodoItem


class TestTodoServiceInitialization:
    """Tests for service setup."""

    def test_init_empty(self):
        """Service starts empty."""
        service = TodoService()
        assert service.count() == 0
        assert service.get_all() == []


class TestTodoServiceAdd:
    """Tests for add operation."""

    def test_add_single(self):
        """Add one todo."""
        service = TodoService()
        todo = service.add("Buy milk")
        assert todo.id == 1
        assert todo.description == "Buy milk"
        assert todo.completed is False
        assert todo.created_at is not None
        assert service.count() == 1

    def test_add_multiple_auto_increment(self):
        """Multiple adds get sequential IDs."""
        service = TodoService()
        todo1 = service.add("Task 1")
        todo2 = service.add("Task 2")
        todo3 = service.add("Task 3")
        assert todo1.id == 1
        assert todo2.id == 2
        assert todo3.id == 3
        assert service.count() == 3

    def test_add_strips_whitespace(self):
        """Add strips description whitespace."""
        service = TodoService()
        todo = service.add("  Buy milk  ")
        assert todo.description == "Buy milk"

    def test_add_empty_description_raises(self):
        """Add rejects empty description."""
        service = TodoService()
        with pytest.raises(ValueError, match="description cannot be empty"):
            service.add("")

    def test_add_whitespace_only_raises(self):
        """Add rejects whitespace-only description."""
        service = TodoService()
        with pytest.raises(ValueError, match="description cannot be empty"):
            service.add("   ")

    def test_add_too_long_raises(self):
        """Add rejects description over 500 chars."""
        service = TodoService()
        with pytest.raises(ValueError, match="description must be 500 characters or less"):
            service.add("x" * 501)

    def test_add_non_string_raises(self):
        """Add rejects non-string description."""
        service = TodoService()
        with pytest.raises(ValueError, match="description must be a string"):
            service.add(123)


class TestTodoServiceGetAll:
    """Tests for get_all operation."""

    def test_get_all_empty(self):
        """Get all from empty service."""
        service = TodoService()
        assert service.get_all() == []

    def test_get_all_returns_copy(self):
        """Get all returns a copy, not internal reference."""
        service = TodoService()
        service.add("Task 1")
        result1 = service.get_all()
        result2 = service.get_all()
        assert result1 is not result2
        assert result1 == result2

    def test_get_all_filter_completed_true(self):
        """Filter for completed only."""
        service = TodoService()
        todo1 = service.add("Task 1")
        todo2 = service.add("Task 2")
        service.mark_complete(todo2.id)
        completed = service.get_all(filter_completed=True)
        assert len(completed) == 1
        assert completed[0].id == todo2.id

    def test_get_all_filter_completed_false(self):
        """Filter for incomplete only."""
        service = TodoService()
        todo1 = service.add("Task 1")
        todo2 = service.add("Task 2")
        service.mark_complete(todo2.id)
        incomplete = service.get_all(filter_completed=False)
        assert len(incomplete) == 1
        assert incomplete[0].id == todo1.id

    def test_get_all_no_filter(self):
        """Get all without filter returns all."""
        service = TodoService()
        service.add("Task 1")
        service.add("Task 2")
        service.mark_complete(2)
        all_todos = service.get_all()
        assert len(all_todos) == 2


class TestTodoServiceGetById:
    """Tests for get_by_id operation."""

    def test_get_by_id_exists(self):
        """Get existing todo by ID."""
        service = TodoService()
        added = service.add("Test task")
        retrieved = service.get_by_id(added.id)
        assert retrieved is not None
        assert retrieved.id == added.id
        assert retrieved.description == "Test task"

    def test_get_by_id_not_exists(self):
        """Get non-existent ID returns None."""
        service = TodoService()
        assert service.get_by_id(999) is None

    def test_get_by_id_invalid_type(self):
        """Invalid ID type returns None."""
        service = TodoService()
        assert service.get_by_id("abc") is None

    def test_get_by_id_zero(self):
        """Zero ID returns None."""
        service = TodoService()
        assert service.get_by_id(0) is None

    def test_get_by_id_negative(self):
        """Negative ID returns None."""
        service = TodoService()
        assert service.get_by_id(-1) is None


class TestTodoServiceUpdate:
    """Tests for update operation."""

    def test_update_success(self):
        """Update existing todo description."""
        service = TodoService()
        todo = service.add("Old desc")
        updated = service.update(todo.id, "New desc")
        assert updated.description == "New desc"
        assert service.get_by_id(todo.id).description == "New desc"

    def test_update_not_found(self):
        """Update non-existent todo raises."""
        service = TodoService()
        with pytest.raises(ValueError, match="todo not found: 999"):
            service.update(999, "New desc")

    def test_update_invalid_id_type(self):
        """Update with invalid ID type raises."""
        service = TodoService()
        with pytest.raises(ValueError, match="invalid ID"):
            service.update("abc", "New desc")

    def test_update_zero_id(self):
        """Update with zero ID raises."""
        service = TodoService()
        with pytest.raises(ValueError, match="invalid ID: 0"):
            service.update(0, "New desc")

    def test_update_empty_description(self):
        """Update with empty description raises."""
        service = TodoService()
        todo = service.add("Test")
        with pytest.raises(ValueError, match="description cannot be empty"):
            service.update(todo.id, "")


class TestTodoServiceMarkComplete:
    """Tests for mark_complete operation."""

    def test_mark_complete_success(self):
        """Mark existing todo as complete."""
        service = TodoService()
        todo = service.add("Test task")
        assert todo.completed is False
        completed = service.mark_complete(todo.id)
        assert completed.completed is True
        assert service.get_by_id(todo.id).completed is True

    def test_mark_complete_not_found(self):
        """Mark complete non-existent todo raises."""
        service = TodoService()
        with pytest.raises(ValueError, match="todo not found"):
            service.mark_complete(999)

    def test_mark_complete_invalid_id(self):
        """Mark complete with invalid ID raises."""
        service = TodoService()
        with pytest.raises(ValueError, match="invalid ID"):
            service.mark_complete("abc")


class TestTodoServiceDelete:
    """Tests for delete operation."""

    def test_delete_success(self):
        """Delete existing todo returns True."""
        service = TodoService()
        todo = service.add("To delete")
        assert service.count() == 1
        result = service.delete(todo.id)
        assert result is True
        assert service.count() == 0
        assert service.get_by_id(todo.id) is None

    def test_delete_not_found(self):
        """Delete non-existent returns False."""
        service = TodoService()
        result = service.delete(999)
        assert result is False

    def test_delete_invalid_id(self):
        """Delete with invalid ID returns False."""
        service = TodoService()
        assert service.delete("abc") is False
        assert service.delete(0) is False
        assert service.delete(-1) is False


class TestTodoServiceCount:
    """Tests for count operation."""

    def test_count_empty(self):
        """Count on empty service."""
        service = TodoService()
        assert service.count() == 0

    def test_count_after_add(self):
        """Count increases after add."""
        service = TodoService()
        service.add("Task 1")
        assert service.count() == 1
        service.add("Task 2")
        assert service.count() == 2

    def test_count_after_delete(self):
        """Count decreases after delete."""
        service = TodoService()
        todo = service.add("Task")
        assert service.count() == 1
        service.delete(todo.id)
        assert service.count() == 0


class TestTodoServiceIsolation:
    """Tests for service instance isolation."""

    def test_separate_instances_isolated(self):
        """Two service instances don't share data."""
        service1 = TodoService()
        service2 = TodoService()
        service1.add("Task in 1")
        assert service1.count() == 1
        assert service2.count() == 0
