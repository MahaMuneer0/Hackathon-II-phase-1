# Claude Code Instructions

This file provides instructions for Claude Code when working on this project.

## Project Overview

This is a simple command-line Todo application built in Python that runs in the console and stores all tasks only in memory.

## Code Standards

- Use Python 3.13+ with PEP 8 style
- Include type hints everywhere
- Write small functions that do one thing
- Add helpful comments and docstrings
- Follow clean, readable code practices

## Project Structure

- All source code is in the `/src` folder
- `src/models.py` - Contains the Task dataclass
- `src/todo_manager.py` - Contains the TodoManager class with all operations
- `src/main.py` - Contains the console menu loop and entry point
- `README.md` - Setup and run instructions
- `CLAUDE.md` - Instructions for Claude Code

## Tech Stack

- Pure Python (no external libraries except built-in ones)
- In-memory storage only (use a list of Task objects)
- Console interface (input() and print())

## Task Rules

- Each task has an ID
- Title (required, 1-200 characters)
- Description (optional)
- Completed status (True/False)
- Auto-generated ID and created date

## Development Guidelines

- Never write code directly without updating the spec first
- All code should come from Claude Code after specs are refined
- Keep code simple and clean
- Follow the existing architecture patterns
- Maintain the separation of concerns (models, manager/service, UI layers)
- Handle errors gracefully with user-friendly messages
- Ensure the application continues running after errors (no crashes)