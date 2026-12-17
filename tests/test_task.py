
import pytest

from models.user import User
from models.project import Project
from models.task import Task


# Reset class attributes before each test
@pytest.fixture(autouse=True)
def reset_tasks():
    User.users = []
    User.id_counter = 1

    Project.projects = []
    Project.id_counter = 1

    Task.tasks = []
    Task.id_counter = 1


# Create sample users and a project
def setup_project():
    user = User("Emmanuel", "emmanuel@example.com")
    project = Project(
        "Kipearth Website",
        "Build an online grocery platform",
        "2027-01-30",
        user
    )

    return user, project


def test_task_creation():
    user, project = setup_project()

    task = Task("Build homepage", project, user)

    assert task.title == "Build homepage"
    assert task.status == "pending"
    assert task.project_id == project.id
    assert task.assigned_to == user.id


def test_task_belongs_to_project():
    user, project = setup_project()

    task = Task("Build homepage", project, user)

    assert task in project.tasks


def test_mark_task_complete():
    user, project = setup_project()

    task = Task("Build homepage", project, user)

    task.mark_complete()

    assert task.status == "completed"


def test_assign_user_to_task():
    user1, project = setup_project()
    user2 = User("Alex", "alex@example.com")

    task = Task("Build homepage", project)

    task.assign_user(user2)

    assert task.assigned_to == user2.id


def test_add_contributor():
    user1, project = setup_project()
    user2 = User("Alex", "alex@example.com")

    task = Task("Build homepage", project, user1)

    task.add_contributor(user2)

    assert user1.id in task.contributors
    assert user2.id in task.contributors


def test_no_duplicate_contributors():
    user, project = setup_project()

    task = Task("Build homepage", project, user)

    task.add_contributor(user)

    assert task.contributors.count(user.id) == 1


def test_task_creation_class_method():
    user, project = setup_project()

    task = Task.create("Build homepage", project, user)

    assert isinstance(task, Task)
    assert task.title == "Build homepage"


def test_get_all_tasks():
    user, project = setup_project()

    Task("Build homepage", project, user)
    Task("Create login page", project, user)

    tasks = Task.get_all()

    assert len(tasks) == 2


def test_task_to_dict():
    user, project = setup_project()

    task = Task("Build homepage", project, user)

    expected = {
        "id": "T001",
        "project_id": "P001",
        "title": "Build homepage",
        "status": "pending",
        "assigned_to": "U001",
        "contributors": ["U001"]
    }

    assert task.to_dict() == expected


def test_invalid_task_title():
    user, project = setup_project()

    with pytest.raises(ValueError):
        Task("", project, user)


def test_task_without_assignee():
    user, project = setup_project()

    task = Task("Build homepage", project)

    assert task.assigned_to is None
    assert task.contributors == []


def test_task_ids_are_unique():
    user, project = setup_project()

    task1 = Task("Build homepage", project, user)
    task2 = Task("Create login page", project, user)

    assert task1.id == "T001"
    assert task2.id == "T002"

