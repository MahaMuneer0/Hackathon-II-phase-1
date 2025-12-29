# Console Todo App

A simple command-line Todo application built in Python that runs in the console and stores all tasks only in memory.

## Features

- Add new tasks with title and optional description
- List all tasks with ID, status, title, and creation date
- View detailed information about a specific task by ID
- Update task title or description by ID
- Delete tasks by ID
- Mark tasks as complete or incomplete by ID

## Prerequisites

- Python 3.13 or higher

## Setup

1. Clone or download this repository
2. Navigate to the project directory

## Usage

Run the application using the following command:

```bash
python -m src.main
```

The application will present a menu with the following options:

1. Add task
2. List tasks
3. View task
4. Update task
5. Delete task
6. Toggle complete
7. Quit

## How to Use

- **Add task**: Select option 1, enter a title, and optionally a description
- **List tasks**: Select option 2 to see all tasks with their status
- **View task**: Select option 3, enter a task ID to see detailed information
- **Update task**: Select option 4, enter a task ID, and provide new title/description
- **Delete task**: Select option 5, enter a task ID to remove it
- **Toggle complete**: Select option 6, enter a task ID to toggle its completion status
- **Quit**: Select option 7 to exit the application

## Important Notes

- All data is stored in memory only and will be lost when the application exits
- Task IDs are auto-generated and unique within a session
- Invalid inputs will be handled gracefully with error messages
- The application will continue running until option 7 (Quit) is selected

## Project Structure

```
src/
├── __init__.py
├── models.py          # Task dataclass with type hints
├── todo_manager.py    # TodoManager class with all operations
└── main.py            # Console menu loop and entry point
```