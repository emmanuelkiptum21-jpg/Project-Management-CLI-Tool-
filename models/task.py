
class Task:
    """Represents a task belonging to a project."""

    # Class attributes
    tasks = []
    id_counter = 1

    def __init__(self, title, project, assigned_to=None):
        self.title = title
        self.status = "pending"
        self.project_id = project.id
        self.assigned_to = None
        self.contributors = []

        # Generate a unique task ID
        self.id = f"T{Task.id_counter:03d}"
        Task.id_counter += 1

        # Connect the task to its project
        project.add_task(self)

        # Assign a user if one was provided
        if assigned_to is not None:
            self.assign_user(assigned_to)

        # Keep track of all tasks
        Task.tasks.append(self)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Task title cannot be empty")
        self._title = value.strip()

    def mark_complete(self):
        """Mark the task as completed."""
        self.status = "completed"

    def assign_user(self, user):
        """Assign a user to this task."""
        self.assigned_to = user.id
        self.add_contributor(user)

    def add_contributor(self, user):
        """Add a contributor to this task."""
        if user.id not in self.contributors:
            self.contributors.append(user.id)

    @classmethod
    def create(cls, title, project, assigned_to=None):
        """Create a new task."""
        return cls(title, project, assigned_to)

    @classmethod
    def get_all(cls):
        """Return all registered tasks."""
        return cls.tasks.copy()

    def __str__(self):
        return (
            f"{self.id}: {self.title} | "
            f"Status: {self.status} | "
            f"Project: {self.project_id}"
        )

    def to_dict(self):
        """Convert a Task object into a dictionary."""
        return {
            "id": self.id,
            "project_id": self.project_id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to,
            "contributors": self.contributors
        }