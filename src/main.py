"""
Main entry point for the Console Todo App.

This module provides the console interface for the todo application.
"""

from typing import Optional
from .todo_manager import TodoManager
from .models import Task


def main():
    """
    Main function to run the Console Todo App.

    Provides a menu-driven interface for managing tasks.
    """
    manager = TodoManager()

    while True:
        print("\n--- Console Todo App ---")
        print("1. Add task")
        print("2. List tasks")
        print("3. View task")
        print("4. Update task")
        print("5. Delete task")
        print("6. Toggle complete")
        print("7. Quit")

        choice = input("\nEnter your choice (1-7): ").strip()

        try:
            if choice == "1":
                add_task_ui(manager)
            elif choice == "2":
                list_tasks_ui(manager)
            elif choice == "3":
                view_task_ui(manager)
            elif choice == "4":
                update_task_ui(manager)
            elif choice == "5":
                delete_task_ui(manager)
            elif choice == "6":
                toggle_complete_ui(manager)
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")
        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break


def add_task_ui(manager: TodoManager):
    """
    User interface for adding a new task.

    Args:
        manager: The TodoManager instance to use for operations
    """
    title = input("Enter task title: ").strip()

    if not title:
        print("Error: Task title cannot be empty.")
        return

    description_input = input("Enter task description (optional, press Enter to skip): ").strip()
    description = description_input if description_input else None

    try:
        task = manager.add_task(title, description)
        print(f"Task added successfully with ID: {task.id}")
    except ValueError as e:
        print(f"Error: {e}")


def list_tasks_ui(manager: TodoManager):
    """
    User interface for listing all tasks.

    Args:
        manager: The TodoManager instance to use for operations
    """
    tasks = manager.get_all_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print("\n--- All Tasks ---")
    for task in tasks:
        status = "Completed" if task.completed else "Incomplete"
        print(f"{task} | {status} | Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")


def view_task_ui(manager: TodoManager):
    """
    User interface for viewing a specific task by ID.

    Args:
        manager: The TodoManager instance to use for operations
    """
    try:
        task_id = int(input("Enter task ID: "))
        task = manager.get_task_by_id(task_id)

        print(f"\n--- Task Details ---")
        print(f"ID: {task.id}")
        print(f"Title: {task.title}")
        print(f"Description: {task.description if task.description else 'None'}")
        print(f"Status: {'Completed' if task.completed else 'Incomplete'}")
        print(f"Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception:
        print("Error: Invalid task ID format.")


def update_task_ui(manager: TodoManager):
    """
    User interface for updating a task by ID.

    Args:
        manager: The TodoManager instance to use for operations
    """
    try:
        task_id = int(input("Enter task ID to update: "))

        # Get current task to show existing values
        current_task = manager.get_task_by_id(task_id)
        print(f"Current title: {current_task.title}")
        print(f"Current description: {current_task.description if current_task.description else 'None'}")

        new_title = input("Enter new title (or press Enter to keep current): ").strip()
        new_title = new_title if new_title else None

        new_description = input("Enter new description (or press Enter to keep current): ").strip()
        new_description = new_description if new_description else None

        # If no changes provided, use current values
        if new_title is None and new_description is None:
            print("No changes provided.")
            return

        updated_task = manager.update_task(task_id, new_title, new_description)
        print(f"Task updated successfully.")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception:
        print("Error: Invalid task ID format.")


def delete_task_ui(manager: TodoManager):
    """
    User interface for deleting a task by ID.

    Args:
        manager: The TodoManager instance to use for operations
    """
    try:
        task_id = int(input("Enter task ID to delete: "))
        manager.delete_task(task_id)
        print("Task deleted successfully.")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception:
        print("Error: Invalid task ID format.")


def toggle_complete_ui(manager: TodoManager):
    """
    User interface for toggling a task's completion status.

    Args:
        manager: The TodoManager instance to use for operations
    """
    try:
        task_id = int(input("Enter task ID to toggle: "))
        task = manager.toggle_complete(task_id)
        status = "completed" if task.completed else "incomplete"
        print(f"Task marked as {status}.")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception:
        print("Error: Invalid task ID format.")


if __name__ == "__main__":
    main()