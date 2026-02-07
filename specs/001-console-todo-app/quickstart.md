# Quickstart: Phase I Console Todo App

## Prerequisites
- Python 3.13+
- UV package manager (`pip install uv`)

## Setup
```bash
uv init todo-app
cd todo-app
uv add pytest --dev  # Optional for testing
```

## Project Structure
```
src/
├── models/
│   └── todo_item.py
├── services/
│   └── todo_service.py
└── cli/
    └── main.py

tests/
├── unit/
└── integration/

specs/001-console-todo-app/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
└── contracts/
    ├── todo_service.md
    └── cli.md
```

## Run
```bash
uv run python src/cli/main.py
```

Expected menu:
```
1. Add Todo
2. List Todos
3. Update Todo
4. Delete Todo
5. Mark Complete
6. Exit
```

## Test
```bash
uv run pytest tests/
```

## Success Indicators
- Menu displays correctly
- All CRUD operations work in-memory
- Data lost on exit
- pytest passes 100%