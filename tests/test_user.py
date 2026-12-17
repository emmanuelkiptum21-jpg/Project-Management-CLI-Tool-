
import pytest

from models.person import Person
from models.user import User


# Reset class attributes before each test
@pytest.fixture(autouse=True)
def reset_users():
    User.users = []
    User.id_counter = 1


def test_user_creation():
    user = User("Emmanuel", "emmanuel@example.com")

    assert user.name == "Emmanuel"
    assert user.email == "emmanuel@example.com"
    assert user.id == "U001"


def test_user_inherits_from_person():
    user = User("Alex", "alex@example.com")

    assert isinstance(user, Person)


def test_user_can_add_project():
    user = User("Emmanuel", "emmanuel@example.com")

    project = "Kipearth Website"
    user.add_project(project)

    assert project in user.projects
    assert project in user.list_projects()


def test_create_class_method():
    user = User.create("Alex", "alex@example.com")

    assert isinstance(user, User)
    assert user.name == "Alex"


def test_get_all_users():
    User("Emmanuel", "emmanuel@example.com")
    User("Alex", "alex@example.com")

    users = User.get_all()

    assert len(users) == 2
    assert users[0].name == "Emmanuel"
    assert users[1].name == "Alex"


def test_user_to_dict():
    user = User("Emmanuel", "emmanuel@example.com")

    expected = {
        "id": "U001",
        "name": "Emmanuel",
        "email": "emmanuel@example.com"
    }

    assert user.to_dict() == expected


def test_invalid_user_name():
    with pytest.raises(ValueError):
        User("", "emmanuel@example.com")


def test_invalid_user_email():
    with pytest.raises(ValueError):
        User("Emmanuel", "invalid-email")


def test_user_ids_are_unique():
    user1 = User("Emmanuel", "emmanuel@example.com")
    user2 = User("Alex", "alex@example.com")

    assert user1.id == "U001"
    assert user2.id == "U002"
