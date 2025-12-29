<!--
Sync Impact Report:
- Version change: N/A → 1.0.0 (initial version)
- Added sections: Core Principles (6 principles), Additional Constraints, Development Workflow, Governance
- Templates requiring updates: N/A (initial creation)
- Follow-up TODOs: None
-->
# Todo App Phase I Constitution

## Core Principles

### I. Spec-Driven Development
Never write code directly. Always write or update a spec first. Only implement after a clear task from /sp.tasks.

### II. No Manual Coding
The human will not type code themselves. All code comes from Claude Code after specs are refined.

### III. Clean and Simple Code
Use Python 3.13+ with PEP 8 style, type hints everywhere, small functions that do one thing, and helpful comments and docstrings.

### IV. Project Structure
All code in /src folder with main file at src/main.py and other files like src/models.py, src/todo_manager.py. Include README.md with run instructions and CLAUDE.md for Claude Code instructions.

### V. Tech Stack Constraints
Use pure Python with no external libraries except built-in ones, in-memory storage only (list of dicts or simple class), and console interface (input() and print()).

### VI. Task Rules
Each task has an ID with title (required, 1-200 characters), description (optional), completed status (True/False), and auto-generated ID and created date.

## Additional Constraints

### Testing Mindset
Code should be easy to test. We will add real tests later, but think about it now.

### Agent Behavior
Always reference the spec or task you are working on. If something is unclear, ask to update the spec. Never add extra features without a new spec.

## Development Workflow

### Implementation Rules
- Follow Spec-Driven Only: Never write code directly
- No Manual Coding: All code from Claude Code after specs
- Clean and Simple: Python 3.13+, PEP 8, type hints, small functions
- Project Structure: /src folder with main.py, models.py, todo_manager.py
- Tech Stack: Pure Python, in-memory storage, console interface
- Task Rules: ID, title, description, completed status, auto-generated fields
- Testing Mindset: Code should be easy to test
- Agent Behavior: Reference specs, ask for clarifications, no extra features

## Governance

All development must follow the non-negotiable rules defined in this constitution. Changes to these rules require updating this constitution first. The constitution supersedes all other development practices and guidelines.

**Version**: 1.0.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28