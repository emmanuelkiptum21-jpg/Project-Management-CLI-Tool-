
import pytest

from models.user import User
from models.project import Project


# Reset project and user data before each test
@pytest.fixture(autouse=True)
def reset_projects():
    User.users = []
    User.id_counter = 1

    Project.projects = []
    Project.id_counter = 1


def create_user():
    return User("Emmanuel", "emmanuel@example.com")


def test_project_creation():
    user = create_user()

    project = Project(
        "Kipearth Website",
        "Build an online grocery platform",
        "2027-01-30",
        user
    )

    assert project.title == "Kipearth Website"
    assert project.description == "Build an online grocery platform"
    assert project.due_date == "2027-01-30"
    assert project.user_id == user.id


def test_project_belongs_to_user():
    user = create_user()

    project = Project(
        "CLI Tool",
        "Build a command line application",
        "2027-02-15",
        user
    )

    assert project in user.projects


def test_project_add_task():
    user = create_user()

    project = Project(
        "CLI Tool",
        "Build a command line application",
        "2027-02-15",
        user
    )

    task = "Implement add-task"

    project.add_task(task)

    assert task in project.tasks
    assert task in project.list_tasks()


def test_project_creation_class_method():
    user = create_user()

    project = Project.create(
        "Website",
        "Build a website",
        "2027-03-10",
        user
    )

    assert isinstance(project, Project)
    assert project.title == "Website"


def test_get_all_projects():
    user = create_user()

    Project("Website", "Build website", "2027-03-10", user)
    Project("Mobile App", "Build application", "2027-04-15", user)

    projects = Project.get_all()

    assert len(projects) == 2
    assert projects[0].title == "Website"
    assert projects[1].title == "Mobile App"


def test_project_to_dict():
    user = create_user()

    project = Project(
        "Kipearth Website",
        "Build an online grocery platform",
        "2027-01-30",
        user
    )

    expected = {
        "id": "P001",
        "user_id": "U001",
        "title": "Kipearth Website",
        "description": "Build an online grocery platform",
        "due_date": "2027-01-30"
    }

    assert project.to_dict() == expected


def test_invalid_project_title():
    user = create_user()

    with pytest.raises(ValueError):
        Project("", "Description", "2027-01-30", user)


def test_invalid_due_date():
    user = create_user()

    with pytest.raises(ValueError):
        Project(
            "Website",
            "Build website",
            "2027-15-50",
            user
        )


def test_project_without_due_date():
    user = create_user()

    project = Project(
        "Website",
        "Build website",
        None,
        user
    )

    assert project.due_date is None


def test_project_ids_are_unique():
    user = create_user()

    project1 = Project("Website", "First project", None, user)
    project2 = Project("Mobile App", "Second project", None, user)

    assert project1.id == "P001"
    assert project2.id == "P002"
