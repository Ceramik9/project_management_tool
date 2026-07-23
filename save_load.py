from pathlib import Path
import json
from ticket import *

"""This module allows for saving to and loading from data.json all project data."""

"""Save Data"""
def save_data(project: Project) -> None:
    """ Used to save data in 'data.json' from main menu"""
    path = Path("./data.json")
    with open(path, "w") as f:
        json.dump(project.to_dict(), f, indent=4)
        return

"""Load Data"""
def load_tasks(data: dict) -> dict[str, Task]:
    tasks = {}
    for key, value in data.items():
        tasks[key] = Task(
            type = value["type"],
            id = value["id"],
            title = value["title"],
            status = value["status"],
            owner = value["owner"],
            description = value["description"],
            estimate = value["estimate"],
            parent_goal = value["parent_goal"],
            parent_epic = value["parent_epic"]
        )
    return tasks

def load_epics(data: dict) -> dict[str, Epic]:
    epics = {}
    for key, value in data.items():
        epics[key] = Epic(
            type = value["type"],
            id = value["id"],
            title = value["title"],
            status = value["status"],
            owner = value["owner"],
            description = value["description"],
            parent_goal = value["parent_goal"],
            children = load_tasks(value["children"])
        )
    return epics

def load_goals(data: dict) -> dict[str, Goal]:
    goals = {}
    for key, value in data.items():
        goals[key] = Goal(
            type = value["type"],
            id = value["id"],
            title = value["title"],
            status = value["status"],
            owner = value["owner"],
            description = value["description"],
            children = load_epics(value["children"])
        )
    return goals

def to_ticket_class(data) -> Project:
    return Project(data["id"], data["budget"], dict(load_goals(data["children"])))

def load_data() -> dict | None:
    """Used to load project data from data.json from main menu"""
    path = Path("./data.json")
    if path.exists():
        with open (path, "r") as f:
            data = json.loads(f.read())
        return to_ticket_class(data)
    print("ERROR: No 'data.json' file present")
    return

