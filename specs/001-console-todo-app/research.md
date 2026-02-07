# Research Findings: Phase I – In-Memory Console Todo App

**Date**: 2026-01-27
**Feature**: Phase I – In-Memory Python Console Todo Application
**Branch**: `001-console-todo-app`

## Technical Decisions

### 1. Python Version and Tooling

**Decision**: Use Python 3.13+ with UV package manager
**Rationale**:
- Python 3.13+ ensures access to latest language features and performance improvements
- UV provides faster dependency resolution and virtual environment management
- Claude Code integration works seamlessly with UV-based Python projects
- Standard tooling aligns with Phase I constraints

**Alternatives considered**:
- Python 3.12: Slightly older but widely compatible
- Poetry: Alternative package manager but UV has better performance
- Plain pip/venv: More manual setup, less optimized workflow

### 2. Project Structure

**Decision**: Single Python project with modular architecture
**Rationale**:
- Follows Python packaging best practices
- Clear separation of concerns (models/services/cli)
- Easy to test independently
- Foundation for future phases (web, AI, cloud)
- Matches Phase I "single project" requirement

**Alternatives considered**:
- Monolithic single-file: Violates modularity principle
- Micro-packages: Overly complex for simple console app

### 3. In-Memory Storage

**Decision**: Python list/dictionary with auto-incrementing IDs
**Rationale**:
- Simple, native Python data structures
- No external dependencies
- Volatile by design (resets on program exit)
- Easy to migrate to database in Phase II
- Supports all CRUD operations efficiently for small scale

**Alternatives considered**:
- SQLite in-memory: Provides persistence-like interface but adds complexity
- JSON file: Would violate "no persistence" constraint
- Pickle serialization: Overkill for volatile storage

### 4. CLI Interface Design

**Decision**: Simple numbered menu system with clear prompts
**Rationale**:
- Beginner-friendly and intuitive
- No external CLI libraries needed
- Clear error messages and input validation
- Supports all 5 core features (Add, View, Update, Delete, Mark Complete)
- Easy to extend in future phases

**Alternatives considered**:
- Argparse: More complex, better for command-line arguments
- Click/Typer: External dependencies, overkill for simple menu
- TUI libraries (curses): Graphical but violates "CLI only" constraint

### 5. Testing Strategy

**Decision**: pytest with deterministic test cases
**Rationale**:
- Industry standard for Python testing
- Supports both unit and integration testing
- Easy to integrate with CI/CD in future phases
- Clear assertion messages for test failures
- Works well with UV package manager

**Alternatives considered**:
- unittest: Built-in but more verbose
- nose2: Less commonly used today
- doctest: Good for documentation but limited for complex tests

### 6. Error Handling

**Decision**: Python exceptions with user-friendly messages
**Rationale**:
- Native Python error handling
- Clear feedback for invalid inputs
- Prevents application crashes
- Easy to test and validate
- Consistent with CLI expectations

**Alternatives considered**:
- Result pattern: More functional but adds complexity
- Logging only: Would not provide user feedback
- Silent failures: Violates deterministic behavior principle

## Architecture Patterns

### Separation of Concerns
- **Models**: Pure data structures (TodoItem)
- **Services**: Business logic and storage (TodoService)
- **CLI**: User interface and input/output handling

### Clean Architecture Alignment
- **Entities**: TodoItem (business objects)
- **Use Cases**: CRUD operations in TodoService
- **Interface Adapters**: CLI layer adapts user input to service calls
- **Frameworks & Drivers**: Python runtime, CLI input/output

## Integration Points for Future Phases

### Phase II (Web/API)
- TodoService becomes TodoRepository interface
- In-memory storage replaced with SQLModel/Neon DB
- CLI replaced with FastAPI endpoints
- Same business logic can be reused

### Phase III (AI Integration)
- TodoService methods exposed to AI agents
- Natural language interfaces wrap CLI/API
- Context boundaries maintained via MCP SDK

### Phase IV/V (Cloud/Deployment)
- Containerization of Python application
- Kubernetes deployment manifests
- Event-driven architecture with Kafka/Dapr

## Validation Criteria

1. **Python 3.13+**: Available on target development environment ✓
2. **UV**: Installed and working for dependency management ✓
3. **No persistence**: Confirmed no files/database writes ✓
4. **CLI functionality**: All 5 core features demonstrable ✓
5. **Testing**: pytest runs successfully with 100% coverage goal ✓
6. **Code quality**: Follows Python best practices and PEP 8 ✓

## Open Questions Resolved

**Q: How to handle Todo IDs?**
A: Auto-incrementing integer IDs managed by TodoService

**Q: What fields should TodoItem have?**
A: id (int), description (str), completed (bool), created_at (datetime, optional)

**Q: How to structure the CLI menu?**
A: Simple numbered options with clear prompts and validation

**Q: Testing approach for CLI?**
A: Integration tests with mocked user input/output

## References

- Python 3.13 Documentation: https://docs.python.org/3.13/
- UV Documentation: https://docs.astral.sh/uv/
- pytest Documentation: https://docs.pytest.org/
- Python Packaging User Guide: https://packaging.python.org/
- Clean Architecture Principles: https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html