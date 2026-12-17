
import json
from pathlib import Path

from models.user import User
from models.project import Project
from models.task import Task


# Find the main project directory
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "database.json"


def empty_database():
    """Create an empty database structure."""
    return {
        "users": [],
        "projects": [],
        "tasks": []
    }


def load_data():
    """Load application data from the JSON file."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Database must contain a dictionary.")

        for key in ("users", "projects", "tasks"):
            if key not in data or not isinstance(data[key], list):
                raise ValueError(f"Invalid database section: {key}")

        return data

    except FileNotFoundError:
        data = empty_database()
        save_data(data)
        return data

    except json.JSONDecodeError as error:
        raise ValueError("Database contains invalid JSON.") from error


def save_data(data):
    """Save data into the JSON database."""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("Database saved successfully!")


def save_all_objects():
    """Convert all model objects into dictionaries and save them."""

    data = {
        "users": [user.to_dict() for user in User.get_all()],
        "projects": [project.to_dict() for project in Project.get_all()],
        "tasks": [task.to_dict() for task in Task.get_all()]
    }

    save_data(data)

    return data

def load_all_objects():
    """Recreate User, Project and Task objects from the JSON database."""

    # Load the saved information
    data = load_data()

    # Clear existing objects to prevent duplicates
    User.users = []
    User.id_counter = 1

    Project.projects = []
    Project.id_counter = 1

    Task.tasks = []
    Task.id_counter = 1

    # Store users using their IDs for easy lookup
    users_by_id = {}

    # Recreate users
    for user_data in data["users"]:
        user = User(
            user_data["name"],
            user_data["email"]
        )

        user.id = user_data["id"]
        users_by_id[user.id] = user

    # Store projects using their IDs
    projects_by_id = {}

    # Recreate projects and connect them to their owners
    for project_data in data["projects"]:
        owner = users_by_id.get(project_data["user_id"])

        if owner is None:
            raise ValueError(
                f"Project owner not found: {project_data['user_id']}"
            )

        project = Project(
            project_data["title"],
            project_data["description"],
            project_data["due_date"],
            owner
        )

        project.id = project_data["id"]
        projects_by_id[project.id] = project

    # Recreate tasks and connect them to projects and users
    for task_data in data["tasks"]:
        project = projects_by_id.get(task_data["project_id"])

        if project is None:
            raise ValueError(
                f"Project not found: {task_data['project_id']}"
            )

        assigned_to = users_by_id.get(task_data.get("assigned_to"))

        if task_data.get("assigned_to") and assigned_to is None:
            raise ValueError(
                f"Assigned user not found: {task_data['assigned_to']}"
            )

        task = Task(
            task_data["title"],
            project,
            assigned_to
        )

        task.id = task_data["id"]
        task.status = task_data.get("status", "pending")

        # Restore additional contributors
        task.contributors = []

        for user_id in task_data.get("contributors", []):
            contributor = users_by_id.get(user_id)

            if contributor is not None:
                task.add_contributor(contributor)

    # Restore the next available IDs
    def next_id(records, prefix):
        numbers = []

        for record in records:
            identifier = record["id"]
            if identifier.startswith(prefix):
                numbers.append(int(identifier[len(prefix):]))

        return max(numbers, default=0) + 1

    User.id_counter = next_id(data["users"], "U")
    Project.id_counter = next_id(data["projects"], "P")
    Task.id_counter = next_id(data["tasks"], "T")

    print("Database objects loaded successfully!")

    return (
        User.get_all(),
        Project.get_all(),
        Task.get_all()
    )
