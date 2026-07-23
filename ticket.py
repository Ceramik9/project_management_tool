"""Ticket Classes"""

from enum import Enum

class Status(Enum):
    TO_DO = "To Do"
    IN_PROGRESS = "In Progress"
    IN_REVIEW = "In Review"
    DONE = "Done"

class TicketType(Enum):
    GOAL = "Goal"
    EPIC = "Epic"
    TASK = "Task"

class Ticket:
    """Parent class of all tikcet types"""
    def __init__(self, id: int, title: str, status: str, owner: str, description: str="") -> None:
        self.id: int = id
        self.title: str = title
        self.status: str = status
        self.owner: str = owner
        self.description: str = description

    def __repr__(self) -> None:
        return

    def to_dict(self) -> dict:
        return

class Task(Ticket):
    """Task Ticket Type"""
    def __init__(self, id: int, title: str, status: str, owner: str, description: str, estimate: float, parent_goal: str, parent_epic: str, type: str=TicketType.TASK.value) -> None:
        super().__init__(id, title, status, owner, description)
        self.estimate: float = estimate
        self.parent_goal: str = parent_goal
        self.parent_epic: str = parent_epic
        self.type: str = type

    def __repr__(self) -> str:
        return f"Task-{self.id}"

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "owner": self.owner,
            "description": self.description,
            "estimate": self.estimate,
            "parent_goal": self.parent_goal,
            "parent_epic": self.parent_epic,
            "type": self.type
        }

class Epic(Ticket):
    """Epic Ticket Type"""
    def __init__(self, id: int, title: str, status: str, owner: str, description: str, parent_goal: str, type: str=TicketType.EPIC.value, children: dict = {}) -> None:
        super().__init__(id, title, status, owner, description)
        self.parent_goal: str = parent_goal
        self.type: str = type
        self.children: dict = children

    def __repr__(self) -> str:
        return f"Epic-{self.id}"

    def to_dict(self) -> dict:
        children_dict = {}
        for key, ticket in self.children.items():
            children_dict[key] = ticket.to_dict()
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "owner": self.owner,
            "description": self.description,
            "parent_goal": self.parent_goal,
            "type": self.type,
            "children": children_dict,
        }

class Goal(Ticket):
    """Goal Ticket Type"""
    def __init__(self, id: int, title, status: Status, owner: str, description: str, type: str=TicketType.GOAL.value, children: dict = {}) -> None:
        super().__init__(id, title, status, owner, description)
        self.type: str = type
        self.children: dict = children 

    def __repr__(self) -> str:
        return f"Goal-{self.id}"

    def to_dict(self) -> dict:
        children_dict = {}
        for key, ticket in self.children.items():
            children_dict[key] = ticket.to_dict()
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "owner": self.owner,
            "description": self.description,
            "type": self.type,
            "children": children_dict,
    }

class Project:
    """Project root class"""
    def __init__(self, id: int=1, budget: int=0, children: dict={}) -> None:
        self.type = "Project"
        self.id: int = id
        self.budget = budget
        self.children: dict = children

    def __index__(self) -> int:
        return self.id

    def to_dict(self) -> dict:
        children_dict = {}
        for key, ticket in self.children.items():
            children_dict[key] = ticket.to_dict()
        return {
            "id": self.id,
            "budget": self.budget,
            "children": children_dict
        }

def create_ticket(project: Project) -> None:
    print("Select ticket type: Goal, Epic, Task ")
    ticket_type = input().title()

    if ticket_type == TicketType.GOAL.value:
        ticket = Goal(
            type = TicketType.GOAL.value,
            id = str(project.id),
            title = input("Title: "),
            status = Status.TO_DO.value,
            owner = input("Owner: "),
            description = input("Description: "),
        )
        project.children[ticket.id] = ticket

    elif ticket_type == TicketType.EPIC.value:
        ticket = Epic(
            type = TicketType.EPIC.value,
            id = str(project.id),
            title = input("Title: "),
            status = Status.TO_DO.value,
            owner = input("Owner: "),
            description = input("Description: "),
            parent_goal = input("Parent Goal: ")
        )
        if ticket.parent_goal not in project.children:
            print(f"ERROR: Goal '{ticket.parent_goal}' does not exist.\n")
            return
        project.children[ticket.parent_goal].children[ticket.id] = ticket

    elif ticket_type == TicketType.TASK.value:
        try:
            ticket = Task(
                type = TicketType.TASK.value,
                id = str(project.id),
                title = input("Title: "),
                status = Status.TO_DO.value,
                owner = input("Owner: "),
                description = input("Description: "),
                estimate = float(input("Estimate: ")),
                parent_goal = input("Parent Goal: "),
                parent_epic = input("Parent Epic: ")
            )
        except ValueError:
            print("ERROR: Invalid Estimate value.\n")
            return
        else:
            if ticket.parent_goal not in project.children:
                print(f"ERROR: Goal '{ticket.parent_goal}' does not exist.\n")
                return
            if ticket.parent_epic not in project.children[ticket.parent_goal].children:
                print(f"ERROR: Epic '{ticket.parent_epic}' does not exist.\n")
                return
            project.children[ticket.parent_goal].children[ticket.parent_epic].children[ticket.id] = ticket

    else:
        print("ERROR: Invalid ticket type.")
        return
    project.id += 1
    print(f"Ticket {ticket.id} has been created!")
    return

