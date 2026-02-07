"""Console-based CLI for the Todo application."""
import sys

from src.services.todo_service import TodoService


class TodoCLI:
    """Interactive command-line interface for managing todos."""

    def __init__(self) -> None:
        """Initialize the CLI with a fresh service instance."""
        self._service = TodoService()

    def _display_menu(self) -> None:
        """Print the main menu options."""
        print("\nTodo App Menu:")
        print("1. Add Todo")
        print("2. List Todos")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Mark Complete")
        print("6. Exit")

    def _get_menu_choice(self) -> int | None:
        """Get and validate menu choice from user.

        Returns:
            Integer 1-6 for valid choice, None to reprompt.
        """
        try:
            choice = input("Enter choice: ").strip()
            if not choice:
                print("Error: Please enter a choice.")
                return None

            choice_num = int(choice)
            if choice_num < 1 or choice_num > 6:
                print("Error: Please enter a number between 1 and 6.")
                return None

            return choice_num
        except ValueError:
            print("Error: Please enter a valid number.")
            return None

    def _get_description(self, prompt: str = "Enter description: ") -> str | None:
        """Get and validate todo description from user.

        Args:
            prompt: The prompt to display.

        Returns:
            Validated description or None if invalid.
        """
        description = input(prompt).strip()

        if not description:
            print("Error: Description cannot be empty.")
            return None

        if len(description) > 500:
            print("Error: Description must be 500 characters or less.")
            return None

        return description

    def _get_todo_id(self, prompt: str = "Enter todo ID: ") -> int | None:
        """Get and validate todo ID from user.

        Args:
            prompt: The prompt to display.

        Returns:
            Valid positive integer ID or None if invalid.
        """
        try:
            id_str = input(prompt).strip()
            if not id_str:
                print("Error: ID cannot be empty.")
                return None

            todo_id = int(id_str)
            if todo_id <= 0:
                print("Error: ID must be a positive number.")
                return None

            return todo_id
        except ValueError:
            print("Error: Please enter a valid number.")
            return None

    def _handle_add(self) -> None:
        """Handle add todo menu option."""
        description = self._get_description()
        if description is None:
            return

        try:
            todo = self._service.add(description)
            print(f"Todo added successfully with ID {todo.id}.")
        except ValueError as e:
            print(f"Error: {e}")

    def _handle_list(self) -> None:
        """Handle list todos menu option."""
        todos = self._service.get_all()

        if not todos:
            print("No todos yet. Add one with option 1.")
            return

        print()
        for todo in todos:
            status = "[x]" if todo.completed else "[ ]"
            print(f"{todo.id}. {status} {todo.description}")

    def _handle_update(self) -> None:
        """Handle update todo menu option."""
        todo_id = self._get_todo_id()
        if todo_id is None:
            return

        todo = self._service.get_by_id(todo_id)
        if todo is None:
            print(f"Invalid ID: {todo_id}. Try again.")
            return

        print(f"Current description: {todo.description}")
        new_description = self._get_description("Enter new description: ")
        if new_description is None:
            return

        try:
            self._service.update(todo_id, new_description)
            print("Todo updated successfully.")
        except ValueError as e:
            print(f"Error: {e}")

    def _handle_delete(self) -> None:
        """Handle delete todo menu option."""
        todo_id = self._get_todo_id()
        if todo_id is None:
            return

        deleted = self._service.delete(todo_id)
        if deleted:
            print("Todo deleted successfully.")
        else:
            print(f"Invalid ID: {todo_id}. Try again.")

    def _handle_mark_complete(self) -> None:
        """Handle mark complete menu option."""
        todo_id = self._get_todo_id()
        if todo_id is None:
            return

        try:
            self._service.mark_complete(todo_id)
            print("Todo marked as complete.")
        except ValueError:
            print(f"Invalid ID: {todo_id}. Try again.")

    def run(self) -> None:
        """Run the main application loop."""
        print("Welcome to Console Todo App!")

        while True:
            self._display_menu()
            choice = self._get_menu_choice()

            if choice is None:
                continue

            if choice == 1:
                self._handle_add()
            elif choice == 2:
                self._handle_list()
            elif choice == 3:
                self._handle_update()
            elif choice == 4:
                self._handle_delete()
            elif choice == 5:
                self._handle_mark_complete()
            elif choice == 6:
                print("Goodbye!")
                sys.exit(0)


def main() -> None:
    """Application entry point."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()
