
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
