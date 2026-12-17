
from models.person import Person


class User(Person):
    """Represents a user who manages projects."""

    # Class attributes
    users = []
    id_counter = 1

    def __init__(self, name, email):
        # Initialize name and email from the parent class
        super().__init__(name, email)

        # Give each user a unique ID
        self.id = f"U{User.id_counter:03d}"
        User.id_counter += 1

        # Every user starts with an empty project list
        self.projects = []

        # Keep track of all created users
        User.users.append(self)

    def add_project(self, project):
        """Add a project to this user's projects."""
        self.projects.append(project)

    def list_projects(self):
        """Return all projects belonging to this user."""
        return self.projects

    @classmethod
    def create(cls, name, email):
        """Create a new user."""
        return cls(name, email)

    @classmethod
    def get_all(cls):
        """Return all registered users."""
        return cls.users.copy()

    def to_dict(self):
        """Convert a User object into a dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }

    def __str__(self):
        return f"{self.id}: {self.name} - {self.email}"
