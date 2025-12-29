"""
Todo Manager for the Console Todo App.

This module manages the collection of tasks and provides methods for
CRUD operations on tasks.
"""

from typing import List, Optional
from .models import Task


class TodoManager:
    """
    Manages the collection of tasks in memory.

    Provides methods for all CRUD operations on tasks.
    """

    def __init__(self):
        """Initialize the TodoManager with an empty list of tasks and starting ID counter."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task to the collection.

        Args:
            title: The required title of the task
            description: Optional description of the task

        Returns:
            The newly created Task object

        Raises:
            ValueError: If title is empty or None
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip() if description else None,
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the collection.

        Returns:
            List of all Task objects
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Get a specific task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object with the specified ID

        Raises:
            ValueError: If no task with the given ID exists
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} not found")

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        """
        Update an existing task's title or description.

        Args:
            task_id: The ID of the task to update
            title: New title for the task (optional)
            description: New description for the task (optional)

        Returns:
            The updated Task object

        Raises:
            ValueError: If no task with the given ID exists or if title is empty
        """
        task = self.get_task_by_id(task_id)

        # Update title if provided
        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            task.title = title.strip()

        # Update description if provided
        if description is not None:
            task.description = description.strip() if description else None

        return task

    def delete_task(self, task_id: int) -> None:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Raises:
            ValueError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)
        self._tasks.remove(task)

    def toggle_complete(self, task_id: int) -> Task:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            The updated Task object

        Raises:
            ValueError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)
        task.completed = not task.completed
        return task