
import argparse

from rich.console import Console
from rich.table import Table

from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_all_objects, save_all_objects


console = Console()


# =====================================
# HELPER FUNCTIONS
# =====================================

def find_user(identifier):
    """Find a user by ID or name."""
    for user in User.get_all():
        if (
            user.id.lower() == identifier.lower()
            or user.name.lower() == identifier.lower()
        ):
            return user
    return None


def find_project(identifier):
    """Find a project by ID or title."""
    for project in Project.get_all():
        if (
            project.id.lower() == identifier.lower()
            or project.title.lower() == identifier.lower()
        ):
            return project
    return None


def find_task(identifier):
    """Find a task by ID or title."""
    for task in Task.get_all():
        if (
            task.id.lower() == identifier.lower()
            or task.title.lower() == identifier.lower()
        ):
            return task
    return None


# =====================================
# DISPLAY FUNCTIONS
# =====================================

def show_users(users):
    """Display registered users."""
    if not users:
        console.print("[yellow]No users found.[/yellow]")
        return

    table = Table(title="Registered Users")
    table.add_column("ID", style="cyan")
    table.add_column("Name")
    table.add_column("Email")

    for user in users:
        table.add_row(user.id, user.name, user.email)

    console.print(table)


def show_projects(projects):
    """Display registered projects."""
    if not projects:
        console.print("[yellow]No projects found.[/yellow]")
        return

    table = Table(title="Projects")
    table.add_column("ID", style="cyan")
    table.add_column("Title")
    table.add_column("Owner")
    table.add_column("Due Date")

    for project in projects:
        table.add_row(
            project.id,
            project.title,
            project.user_id,
            project.due_date or "Not set"
        )

    console.print(table)


def show_tasks(tasks):
    """Display registered tasks."""
    if not tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return

    table = Table(title="Project Tasks")
    table.add_column("ID", style="cyan")
    table.add_column("Title")
    table.add_column("Project")
    table.add_column("Assigned To")
    table.add_column("Status")

    for task in tasks:
        table.add_row(
            task.id,
            task.title,
            task.project_id,
            task.assigned_to or "Unassigned",
            task.status
        )

    console.print(table)


# =====================================
# CLI ARGUMENT CONFIGURATION
# =====================================

def build_parser():
    """Create the command-line argument parser."""

    parser = argparse.ArgumentParser(
        description="Python Project Management CLI Tool"
    )

    # FIX: A command is optional so the help menu can be displayed.
    subparsers = parser.add_subparsers(
        dest="command",
        required=False
    )

    # Add user
    add_user = subparsers.add_parser("add-user")
    add_user.add_argument("--name", required=True)
    add_user.add_argument("--email", required=True)

    # List users
    subparsers.add_parser("list-users")

    # Update user
    update_user = subparsers.add_parser("update-user")
    update_user.add_argument("--user", required=True)
    update_user.add_argument("--name")
    update_user.add_argument("--email")

    # Add project
    add_project = subparsers.add_parser("add-project")
    add_project.add_argument("--user", required=True)
    add_project.add_argument("--title", required=True)
    add_project.add_argument("--description", default="")
    add_project.add_argument("--due-date")

    # List projects
    list_projects = subparsers.add_parser("list-projects")
    list_projects.add_argument("--user")

    # Search projects
    search_projects = subparsers.add_parser("search-projects")
    search_projects.add_argument("--user", required=True)

    # Update project
    update_project = subparsers.add_parser("update-project")
    update_project.add_argument("--project", required=True)
    update_project.add_argument("--title")
    update_project.add_argument("--description")
    update_project.add_argument("--due-date")

    # Add task
    add_task = subparsers.add_parser("add-task")
    add_task.add_argument("--project", required=True)
    add_task.add_argument("--title", required=True)
    add_task.add_argument("--assigned-to")

    # List tasks
    list_tasks = subparsers.add_parser("list-tasks")
    list_tasks.add_argument("--project")

    # Complete task
    complete_task = subparsers.add_parser("complete-task")
    complete_task.add_argument("--task", required=True)

    # Assign task
    assign_task = subparsers.add_parser("assign-task")
    assign_task.add_argument("--task", required=True)
    assign_task.add_argument("--user", required=True)

    # Add contributor
    add_contributor = subparsers.add_parser("add-contributor")
    add_contributor.add_argument("--task", required=True)
    add_contributor.add_argument("--user", required=True)

    # Update task
    update_task = subparsers.add_parser("update-task")
    update_task.add_argument("--task", required=True)
    update_task.add_argument("--title")

    return parser


# =====================================
# MAIN APPLICATION
# =====================================

def main():
    """Run the project management CLI."""

    parser = build_parser()
    args = parser.parse_args()

    # Display help when no command is provided
    if args.command is None:
        parser.print_help()
        return 0

    try:
        # Load previously saved objects
        load_all_objects()

        # ---------------------------------
        # USER COMMANDS
        # ---------------------------------

        if args.command == "add-user":
            user = User.create(args.name, args.email)
            save_all_objects()
            console.print(f"[green]User created:[/green] {user}")

        elif args.command == "list-users":
            show_users(User.get_all())

        elif args.command == "update-user":
            user = find_user(args.user)

            if user is None:
                raise ValueError("User not found.")

            if not args.name and not args.email:
                raise ValueError("Provide a name or email to update.")

            if args.name:
                user.name = args.name

            if args.email:
                user.email = args.email

            save_all_objects()
            console.print("[green]User updated successfully![/green]")

        # ---------------------------------
        # PROJECT COMMANDS
        # ---------------------------------

        elif args.command == "add-project":
            user = find_user(args.user)

            if user is None:
                raise ValueError("User not found.")

            project = Project.create(
                args.title,
                args.description,
                args.due_date,
                user
            )

            save_all_objects()
            console.print(f"[green]Project created:[/green] {project}")

        elif args.command == "list-projects":
            if args.user:
                user = find_user(args.user)

                if user is None:
                    raise ValueError("User not found.")

                show_projects(user.list_projects())
            else:
                show_projects(Project.get_all())

        elif args.command == "search-projects":
            user = find_user(args.user)

            if user is None:
                raise ValueError("User not found.")

            show_projects(user.list_projects())

        elif args.command == "update-project":
            project = find_project(args.project)

            if project is None:
                raise ValueError("Project not found.")

            if (
                args.title is None
                and args.description is None
                and args.due_date is None
            ):
                raise ValueError("Provide a project field to update.")

            if args.title is not None:
                project.title = args.title

            if args.description is not None:
                project.description = args.description

            if args.due_date is not None:
                project.due_date = args.due_date

            save_all_objects()
            console.print("[green]Project updated successfully![/green]")

        # ---------------------------------
        # TASK COMMANDS
        # ---------------------------------

        elif args.command == "add-task":
            project = find_project(args.project)

            if project is None:
                raise ValueError("Project not found.")

            assigned_user = None

            if args.assigned_to:
                assigned_user = find_user(args.assigned_to)

                if assigned_user is None:
                    raise ValueError("Assigned user not found.")

            task = Task.create(
                args.title,
                project,
                assigned_user
            )

            save_all_objects()
            console.print(f"[green]Task created:[/green] {task}")

        elif args.command == "list-tasks":
            if args.project:
                project = find_project(args.project)

                if project is None:
                    raise ValueError("Project not found.")

                show_tasks(project.list_tasks())
            else:
                show_tasks(Task.get_all())

        elif args.command == "complete-task":
            task = find_task(args.task)

            if task is None:
                raise ValueError("Task not found.")

            task.mark_complete()
            save_all_objects()

            console.print("[green]Task completed successfully![/green]")

        elif args.command == "assign-task":
            task = find_task(args.task)
            user = find_user(args.user)

            if task is None:
                raise ValueError("Task not found.")

            if user is None:
                raise ValueError("User not found.")

            task.assign_user(user)
            save_all_objects()

            console.print("[green]Task assigned successfully![/green]")

        elif args.command == "add-contributor":
            task = find_task(args.task)
            user = find_user(args.user)

            if task is None:
                raise ValueError("Task not found.")

            if user is None:
                raise ValueError("User not found.")

            task.add_contributor(user)
            save_all_objects()

            console.print("[green]Contributor added successfully![/green]")

        elif args.command == "update-task":
            task = find_task(args.task)

            if task is None:
                raise ValueError("Task not found.")

            if not args.title:
                raise ValueError("Provide a new task title.")

            task.title = args.title
            save_all_objects()

            console.print("[green]Task updated successfully![/green]")

    except (ValueError, OSError) as error:
        console.print(f"[red]Error: {error}[/red]")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
