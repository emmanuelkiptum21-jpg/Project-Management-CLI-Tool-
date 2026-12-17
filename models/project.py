
from datetime import datetime


class Project:
    """Represents a project owned by a user."""

    # Class attributes
    projects = []
    id_counter = 1

    def __init__(self, title, description, due_date, user):
        # Instance attributes
        self.title = title
        self.description = description
        self.due_date = due_date

        # Connect the project to its owner
        self.user_id = user.id

        # Every project starts with an empty task list
        self.tasks = []

        # Generate a unique project ID
        self.id = f"P{Project.id_counter:03d}"
        Project.id_counter += 1

        # Add this project to the user's projects
        user.add_project(self)

        # Keep track of all projects
        Project.projects.append(self)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Project title cannot be empty")
        self._title = value.strip()

    @property
    def due_date(self):
        return self._due_date
    @due_date.setter
    def due_date(self, value):
        if value is None or value == "":
            self._due_date = None
            return

        try:
            datetime.strptime(value, "%Y-%m-%d")
        except (ValueError, TypeError):
            raise ValueError(
                "Due date must follow YYYY-MM-DD format"
            )

        self._due_date = value

    def add_task(self, task):
        """Add a task to this project."""
        self.tasks.append(task)

    def list_tasks(self):
        """Return all tasks belonging to this project."""
        return self.tasks.copy()

    @classmethod
    def create(cls, title, description, due_date, user):
        """Create a new project."""
        return cls(title, description, due_date, user)

    @classmethod
    def get_all(cls):
        """Return all registered projects."""
        return cls.projects.copy()

    def __str__(self):
        return (
            f"{self.id}: {self.title} | "
            f"Owner: {self.user_id} | "
            f"Due: {self.due_date}"
        )

    def to_dict(self):
        """Convert a Project object into a dictionary."""
        return {
            "id": self.id,
            "user_id": self.user_id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date
        }