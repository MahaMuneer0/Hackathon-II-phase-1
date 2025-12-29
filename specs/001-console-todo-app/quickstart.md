# Quickstart Guide: Console Todo App

## Setup Instructions

1. Ensure Python 3.13+ is installed on your system
2. Clone or download the repository
3. Navigate to the project root directory

## Running the Application

```bash
python -m src.main
```

## Using the Application

1. The application will display a menu with the following options:
   1. Add task
   2. List tasks
   3. View task
   4. Update task
   5. Delete task
   6. Toggle complete
   7. Quit

2. Enter the number corresponding to your desired action and follow the prompts

## Example Workflow

1. **Add a task**: Select option 1, enter a title, and optionally a description
2. **View all tasks**: Select option 2 to see all tasks with their status
3. **Mark as complete**: Select option 6, enter the task ID to toggle its completion status
4. **Update a task**: Select option 4, enter the task ID, and provide new title/description
5. **Delete a task**: Select option 5, enter the task ID to remove it

## Important Notes

- All data is stored in memory only and will be lost when the application exits
- Task IDs are auto-generated and unique within a session
- Invalid inputs will be handled gracefully with error messages
- The application will continue running until option 7 (Quit) is selected