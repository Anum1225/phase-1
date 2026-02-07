# Data Model: Phase I – In-Memory Console Todo App

**Date**: 2026-01-27
**Feature**: Phase I – In-Memory Python Console Todo Application

## Core Entities

### TodoItem
Represents a single todo task with its state and metadata.

**Attributes**:

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | `int` | Primary key, auto-increment | Unique identifier for the todo item |
| `description` | `str` | Required, non-empty, max 500 chars | Human-readable description of the task |
| `completed` | `bool` | Default: `False` | Completion status of the task |
| `created_at` | `datetime` | Optional, auto-set on creation | Timestamp when the task was created |

**Validation Rules**:
1. `description` must be non-empty string (strip whitespace)
2. `description` length between 1 and 500 characters
3. `id` must be positive integer
4. `created_at` must be timezone-naive UTC datetime if provided

**State Transitions**:
```
Created (completed=False) → Marked Complete (completed=True)
```

**Business Logic**:
- Once marked complete, a todo remains in the list unless explicitly deleted
- Completed todos can be viewed but not edited (update requires unmarking first)
- Delete operation removes todo entirely from memory

### TodoRepository (In-Memory)
Manages collection of TodoItems in memory during application runtime.

**Operations**:

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `add` | `description: str` | `TodoItem` | Creates new todo with auto-increment ID |
| `get_all` | `filter_completed: Optional[bool] = None` | `List[TodoItem]` | Retrieves all todos, optionally filtered |
| `get_by_id` | `id: int` | `Optional[TodoItem]` | Retrieves specific todo by ID |
| `update` | `id: int, description: str` | `TodoItem` | Updates todo description |
| `mark_complete` | `id: int` | `TodoItem` | Marks todo as completed |
| `delete` | `id: int` | `bool` | Removes todo, returns success status |
| `count` | None | `int` | Returns total number of todos |

**Lifecycle Rules**:
1. Repository exists only during application runtime
2. All data is lost when application exits
3. Repository initialized empty on application start
4. No persistence to disk or external storage

## Relationships

**Single Collection**:
- TodoRepository contains a collection of TodoItem instances
- One-to-many relationship: Repository → TodoItems
- No relationships between TodoItems themselves

## Data Integrity Constraints

**Uniqueness**:
- `id` values must be unique across all TodoItems
- No duplicate checking for descriptions (allows similar tasks)

**Referential Integrity**:
- All operations reference todos by `id`
- Invalid `id` references return appropriate error/None
- Deleted todos cannot be referenced

**Temporal Consistency**:
- `created_at` timestamps reflect actual creation time
- No modification timestamps needed for Phase I

## Storage Representation

**In-Memory Structure**:
```python
# Internal representation
{
    "next_id": 1,  # Auto-increment counter
    "todos": {    # Dictionary for O(1) lookup by id
        1: TodoItem(id=1, description="Buy milk", completed=False, created_at=datetime(...)),
        2: TodoItem(id=2, description="Call mom", completed=True, created_at=datetime(...))
    }
}
```

**Performance Characteristics**:
-) Operation: O(1) for get_by_id, update, delete
-) Operation: O(n) for get_all (returns list copy)
-) Memory: Minimal overhead for Python objects
-) No disk I/O or network latency

## Evolution Path

**Phase I → Phase II Migration**:
- TodoItem model remains largely unchanged
- `created_at` becomes required field with database timestamp
- Additional fields may be added (updated_at, priority, due_date)
- TodoRepository interface evolves to SQLModel repository pattern
- Database schema will mirror this model

**Backward Compatibility**:
- Phase I code should work alongside Phase II changes
- New fields should have sensible defaults
- API contracts should remain stable

## Example Data

```python
# Valid TodoItem examples
todo1 = TodoItem(
    id=1,
    description="Complete Phase I spec",
    completed=False,
    created_at=datetime(2026, 1, 27, 10, 30, 0)
)

todo2 = TodoItem(
    id=2,
    description="Review plan.md",
    completed=True,
    created_at=datetime(2026, 1, 27, 9, 15, 0)
)

# Invalid examples (should be rejected)
# - Empty description: ""
# - Too long description: "x" * 501
# - Negative ID: -1
# - Non-string description: 123
```

## Testing Data

**Unit Test Data Sets**:
1. Empty repository (0 todos)
2. Single todo (basic operations)
3. Multiple todos (list operations)
4. Mixed completion status (filtering)
5. Edge cases (max length descriptions)

**Integration Test Scenarios**:
1. Full CRUD cycle (add → view → update → complete → delete)
2. Error conditions (invalid IDs, empty descriptions)
3. State persistence within single session
4. Application restart resets data