
import pytest

import utils.storage as storage

from models.user import User
from models.project import Project
from models.task import Task


# Reset the models and database before every test
@pytest.fixture(autouse=True)
def reset_database(monkeypatch, tmp_path):
    User.users = []
    User.id_counter = 1

    Project.projects = []
    Project.id_counter = 1

    Task.tasks = []
    Task.id_counter = 1

    # Use a temporary database so real data is not overwritten
    database_file = tmp_path / "database.json"
    monkeypatch.setattr(storage, "DATA_FILE", database_file)


def test_empty_database():
    data = storage.load_data()

    assert data == {
        "users": [],
        "projects": [],
        "tasks": []
    }


def test_save_and_load_data():
    data = {
        "users": [
            {
                "id": "U001",
                "name": "Emmanuel",
                "email": "emmanuel@example.com"
            }
        ],
        "projects": [],
        "tasks": []
    }

    storage.save_data(data)

    loaded_data = storage.load_data()

    assert loaded_data == data


def test_invalid_json_file():
    storage.DATA_FILE.write_text(
        "{invalid json",
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        storage.load_data()


def test_save_all_objects():
    user = User("Emmanuel", "emmanuel@example.com")

    project = Project(
        "Kipearth Website",
        "Build an online grocery platform",
        "2027-01-30",
        user
    )

    Task("Build homepage", project, user)

    storage.save_all_objects()

    data = storage.load_data()

    assert len(data["users"]) == 1
    assert len(data["projects"]) == 1
    assert len(data["tasks"]) == 1

    assert data["users"][0]["name"] == "Emmanuel"
    assert data["projects"][0]["title"] == "Kipearth Website"
    assert data["tasks"][0]["title"] == "Build homepage"


def test_load_all_objects():
    data = {
        "users": [
            {
                "id": "U001",
                "name": "Emmanuel",
                "email": "emmanuel@example.com"
            },
            {
                "id": "U002",
                "name": "Alex",
                "email": "alex@example.com"
            }
        ],
        "projects": [
            {
                "id": "P001",
                "user_id": "U001",
                "title": "Kipearth Website",
                "description": "Build an online grocery platform",
                "due_date": "2027-01-30"
            }
        ],
        "tasks": [
            {
                "id": "T001",
                "project_id": "P001",
                "title": "Build homepage",
                "status": "completed",
                "assigned_to": "U001",
                "contributors": ["U001", "U002"]
            }
        ]
    }

    storage.save_data(data)

    users, projects, tasks = storage.load_all_objects()

    assert len(users) == 2
    assert len(projects) == 1
    assert len(tasks) == 1

    assert users[0].name == "Emmanuel"
    assert projects[0].user_id == users[0].id

    assert tasks[0].title == "Build homepage"
    assert tasks[0].status == "completed"
    assert tasks[0].project_id == projects[0].id

    assert users[1].id in tasks[0].contributors

    # Check that relationships were reconstructed
    assert projects[0] in users[0].projects
    assert tasks[0] in projects[0].tasks
