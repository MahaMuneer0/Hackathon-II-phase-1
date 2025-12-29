"""
Models for the Console Todo App.

This module defines the data structures used in the application.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id: Auto-generated unique identifier for the task
        title: Required title of the task
        description: Optional description of the task
        completed: Boolean indicating if the task is completed (default: False)
        created_at: Auto-generated timestamp when the task was created
    """

    id: int
    title: str
    description: Optional[str]
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        """Set the created_at timestamp if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()

    def __str__(self) -> str:
        """
        String representation of the task for display purposes.

        Returns:
            Formatted string showing task ID, status, and title
        """
        status = "✅" if self.completed else "❌"
        return f"[{self.id}] {status} {self.title}"