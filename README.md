# Python Project Management CLI Tool

A Python-based Command-Line Interface (CLI) application for managing users, projects, and tasks. The application uses Object-Oriented Programming (OOP), JSON file storage, and command-line arguments to organize project management activities.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
- [How to Use](#how-to-use)
- [Running Tests](#running-tests)
- [Data Storage](#data-storage)
- [Known Issues and Limitations](#known-issues-and-limitations)

## Overview

The Project Management CLI Tool helps administrators manage a team of users, projects, and tasks through terminal commands.

Users can create projects, assign tasks, add contributors, update information, and track task completion.

The application demonstrates Object-Oriented Programming, inheritance, encapsulation, modular programming, CLI development, and JSON persistence.

## Features

### User Management
- Create new users with names and email addresses.
- List all registered users.
- Update user information.
- Assign unique IDs to users.

### Project Management
- Create projects and associate them with users.
- Store project titles, descriptions, and due dates.
- Display all projects or projects belonging to a specific user.
- Search projects by user.
- Update project information.

### Task Management
- Create tasks under specific projects.
- Assign tasks to users.
- Add multiple contributors to a task.
- Mark tasks as completed.
- Update task titles.
- Display all tasks or tasks belonging to a specific project.

### Data Persistence
- Save users, projects, and tasks in JSON format.
- Load saved information when the application starts.
- Maintain relationships between users, projects, and tasks.

### Terminal Interface
- Uses `argparse` for CLI commands.
- Uses `rich` to display formatted terminal tables.
- Provides error messages for invalid operations.

## Technologies Used

- Python 3.10+
- Object-Oriented Programming (OOP)
- argparse
- JSON
- Rich
- pytest
- Git and GitHub

## Project Structure

```text
final_assement/
│
├── main.py
│
├── models/
│   ├── __init__.py
│   ├── person.py
│   ├── user.py
│   ├── project.py
│   └── task.py
│
├── utils/
│   ├── __init__.py
│   └── storage.py
│
├── data/
│   └── database.json
│
├── tests/
│   ├── test_user.py
│   ├── test_project.py
│   ├── test_task.py
│   ├── test_storage.py
│   └── test_cli.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/emmanuelkiptum21-jpg/Project-Management-CLI-Tool-.git
```

### 2. Navigate into the project

```bash
cd Project-Management-CLI-
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

On Linux or macOS:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

If dependencies have not yet been installed, install them using:

```bash
python -m pip install rich pytest
```

## How to Use

Run the application from the project root:

```bash
python main.py --help
```

### Add a User

```bash
python main.py add-user --name "Alex" --email "alex@example.com"
```

### List Users

```bash
python main.py list-users
```

### Update a User

```bash
python main.py update-user --user "Alex" --email "alex.new@example.com"
```

### Add a Project

```bash
python main.py add-project --user "Alex" --title "CLI Tool" --description "Build a command line application"
```

To include a due date:

```bash
python main.py add-project --user "Alex" --title "CLI Tool" --description "Build a CLI" --due-date 2027-02-28
```

### List Projects

```bash
python main.py list-projects
```

To view projects belonging to a particular user:

```bash
python main.py list-projects --user "Alex"
```

### Search Projects by User

```bash
python main.py search-projects --user "Alex"
```

### Update a Project

```bash
python main.py update-project --project "CLI Tool" --description "Updated project description"
```

### Add a Task

```bash
python main.py add-task --project "CLI Tool" --title "Implement add-task" --assigned-to "Alex"
```

### List Tasks

```bash
python main.py list-tasks
```

To display tasks belonging to a particular project:

```bash
python main.py list-tasks --project "CLI Tool"
```

### Assign a Task

```bash
python main.py assign-task --task T001 --user U001
```

### Add a Contributor

```bash
python main.py add-contributor --task T001 --user U002
```

### Complete a Task

```bash
python main.py complete-task --task T001
```

### Update a Task

```bash
python main.py update-task --task T001 --title "Build responsive homepage"
```

Note: Use the actual user, project, and task IDs displayed by your application.

## Running Tests

The project uses pytest for automated testing.

Run all tests:

```bash
python -m pytest -v
```

Run individual test suites:

```bash
python -m pytest tests/test_user.py -v
python -m pytest tests/test_project.py -v
python -m pytest tests/test_task.py -v
python -m pytest tests/test_storage.py -v
python -m pytest tests/test_cli.py -v
```

The test suites cover:

- User creation and validation.
- Project creation and ownership.
- Task assignment and completion.
- Multiple task contributors.
- JSON saving and loading.
- CLI commands and error handling.

## Data Storage

The application uses a local JSON database located at:

```text
data/database.json
```

The database stores three main collections:

- Users
- Projects
- Tasks

Each project references its owner using a user ID, while each task references its project using a project ID.

This approach maintains relationships between application records while keeping the data organized.

## Known Issues and Limitations

- The application currently runs locally through the terminal and does not provide a graphical interface.
- User authentication and administrator role permissions are not implemented.
- Tasks currently support a single primary assignee and multiple contributors.
- Task updates currently support changing the task title; additional editing operations may be added in future versions.
- There are no delete commands for users, projects, or tasks.
- JSON storage is intended for a small local application rather than concurrent multi-user access.

## Future Improvements

- Add user authentication and administrator permissions.
- Support deleting users, projects, and tasks safely.
- Add more task editing options.
- Introduce task priorities and deadlines.
- Improve input validation and reporting.
- Consider migrating JSON storage to a relational database.

## Author

**Emmanuel Kiptum**

GitHub: https://github.com/emmanuelkiptum21-jpg

## License

This project is developed as part of a Python software engineering summative assignment.