# TodoService Contracts

## Methods

### add(description: str) -> TodoItem
**Pre**: description non-empty, len <=500
**Post**: New TodoItem with next_id, created_at set
**Raises**: ValueError if invalid desc
**Returns**: Created TodoItem

### get_all(filter_completed: Optional[bool]=None) -> List[TodoItem]
**Pre**: None
**Post**: Copy of todos, optionally filtered
**Returns**: List[TodoItem]

### get_by_id(id: int) -> Optional[TodoItem]
**Pre**: id >0
**Post**: TodoItem if exists
**Returns**: TodoItem | None

### update(id: int, description: str) -> TodoItem
**Pre**: valid id, valid desc
**Post**: Updated TodoItem
**Raises**: ValueError if invalid

### mark_complete(id: int) -> TodoItem
**Pre**: valid id
**Post**: TodoItem with completed=True
**Raises**: ValueError

### delete(id: int) -> bool
**Pre**: id >0
**Post**: Todo removed if existed
**Returns**: True if deleted

### count() -> int
**Returns**: len(todos)