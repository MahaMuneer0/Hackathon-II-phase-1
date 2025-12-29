# Data Model: Console Todo App

## Task Entity

### Attributes
- **id**: `int` (required, auto-generated, unique)
  - Auto-incremented integer identifier for each task
  - Primary identifier for retrieving/updating/deleting tasks

- **title**: `str` (required)
  - The main description of the task
  - Cannot be empty or None

- **description**: `str | None` (optional)
  - Additional details about the task
  - Can be None if no additional information is provided

- **completed**: `bool` (default: False)
  - Status indicating whether the task is completed
  - Default value is False when creating a new task

- **created_at**: `datetime` (required, auto-generated)
  - Timestamp when the task was created
  - Automatically set when creating a new task

### Dataclass Definition
```python
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Task:
    id: int
    title: str
    description: str | None
    completed: bool
    created_at: datetime
```

## TodoManager Storage

### Internal Structure
- **_tasks**: `list[Task]` (private)
  - In-memory list to store all tasks
  - Provides O(n) search operations for task retrieval

- **_next_id**: `int` (private)
  - Counter to track the next available ID for new tasks
  - Ensures unique IDs across the application lifecycle

### Operations
- Add task: Append to `_tasks` list with auto-generated ID and current timestamp
- Retrieve tasks: Search/filter `_tasks` list by ID or status
- Update task: Find in `_tasks` list by ID and modify attributes
- Delete task: Remove from `_tasks` list by ID
- Toggle completion: Find in `_tasks` list by ID and flip completion status