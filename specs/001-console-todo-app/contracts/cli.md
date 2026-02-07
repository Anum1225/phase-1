# CLI Contracts

## Main Menu
Display:
```
Todo App Menu:
1. Add Todo
2. List Todos
3. Update Todo
4. Delete Todo
5. Mark Complete
6. Exit
Enter choice:
```

## Input Validation
- Menu choice: 1-6 integer, reprompt on invalid
- Description: non-empty str <=500 chars
- ID: positive integer, error on invalid/nonexistent

## Output Formats
- List:
```
1. [ ] Buy milk
2. [x] Call mom
```
- Errors: \"Invalid ID: 999. Try again.\"
- Success: \"Todo added successfully.\"