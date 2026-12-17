
import sys

import main
import utils.storage as storage


# Run CLI commands using simulated terminal arguments
def run_cli(monkeypatch, *args):
    monkeypatch.setattr(sys, "argv", ["main.py", *args])
    return main.main()


# Give every test its own temporary database
def setup_database(monkeypatch, tmp_path):
    database_file = tmp_path / "database.json"
    monkeypatch.setattr(storage, "DATA_FILE", database_file)


def test_add_user(monkeypatch, tmp_path, capsys):
    setup_database(monkeypatch, tmp_path)

    result = run_cli(
        monkeypatch,
        "add-user",
        "--name", "Alex",
        "--email", "alex@example.com"
    )

    output = capsys.readouterr().out

    assert result == 0
    assert "Alex" in output


def test_list_users(monkeypatch, tmp_path, capsys):
    setup_database(monkeypatch, tmp_path)

    run_cli(
        monkeypatch,
        "add-user",
        "--name", "Alex",
        "--email", "alex@example.com"
    )

    run_cli(monkeypatch, "list-users")

    output = capsys.readouterr().out

    assert "Alex" in output
    assert "alex@example.com" in output


def test_add_project(monkeypatch, tmp_path, capsys):
    setup_database(monkeypatch, tmp_path)

    run_cli(
        monkeypatch,
        "add-user",
        "--name", "Alex",
        "--email", "alex@example.com"
    )

    result = run_cli(
        monkeypatch,
        "add-project",
        "--user", "Alex",
        "--title", "CLI Tool",
        "--description", "Build a command line application"
    )

    output = capsys.readouterr().out

    assert result == 0
    assert "CLI Tool" in output


def test_add_and_complete_task(monkeypatch, tmp_path, capsys):
    setup_database(monkeypatch, tmp_path)

    # Create a user
    run_cli(
        monkeypatch,
        "add-user",
        "--name", "Alex",
        "--email", "alex@example.com"
    )

    # Create a project
    run_cli(
        monkeypatch,
        "add-project",
        "--user", "Alex",
        "--title", "CLI Tool"
    )

    # Create a task
    run_cli(
        monkeypatch,
        "add-task",
        "--project", "CLI Tool",
        "--title", "Implement add-task",
        "--assigned-to", "Alex"
    )

    # Complete the task
    result = run_cli(
        monkeypatch,
        "complete-task",
        "--task", "T001"
    )

    # Display tasks
    run_cli(monkeypatch, "list-tasks")

    output = capsys.readouterr().out

    assert result == 0
    assert "Implement add-task" in output
    assert "completed" in output


def test_add_contributor(monkeypatch, tmp_path, capsys):
    setup_database(monkeypatch, tmp_path)

    # Create two users
    run_cli(
        monkeypatch,
        "add-user",
        "--name", "Alex",
        "--email", "alex@example.com"
    )

    run_cli(
        monkeypatch,
        "add-user",
        "--name", "Emmanuel",
        "--email", "emmanuel@example.com"
    )

    # Create a project and task
    run_cli(
        monkeypatch,
        "add-project",
        "--user", "Alex",
        "--title", "CLI Tool"
    )

    run_cli(
        monkeypatch,
        "add-task",
        "--project", "CLI Tool",
        "--title", "Build homepage",
        "--assigned-to", "Alex"
    )

    # Add Emmanuel as another contributor
    result = run_cli(
        monkeypatch,
        "add-contributor",
        "--task", "T001",
        "--user", "U002"
    )

    data = storage.load_data()

    assert result == 0
    assert data["tasks"][0]["contributors"] == ["U001", "U002"]


def test_project_with_unknown_user(monkeypatch, tmp_path, capsys):
    setup_database(monkeypatch, tmp_path)

    result = run_cli(
        monkeypatch,
        "add-project",
        "--user", "Unknown",
        "--title", "CLI Tool"
    )

    output = capsys.readouterr().out

    assert result == 1
    assert "User not found" in output
