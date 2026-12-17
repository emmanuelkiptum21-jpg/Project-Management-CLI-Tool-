
from models.user import User
from models.project import Project
from models.task import Task

from utils.storage import save_all_objects, load_data

# Create a user
user1 = User("Emmanuel", "emmanuel@example.com")

# Create a project belonging to the user
project1 = Project(
    "Kipearth Website",
    "Build an online grocery platform",
    "2027-01-30",
    user1
)

# Create a task belonging to the project
task1 = Task(
    "Build homepage",
    project1,
    user1
)

# Save all objects into the JSON database
save_all_objects()

# Load the saved information
database = load_data()

# Display the saved information
print("\nDATABASE CONTENTS:")
print(database)
