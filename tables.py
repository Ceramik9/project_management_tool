from text import add_text, TextType
from ticket import Ticket, Goal, Epic, Task

"""This module is used to print project table, print current workload for each task owner in the project and set project budget."""

"""
Project Table Template:
print("╔═════════════════════════════════════════════════════════════════════════════════╗")
print("║ GOAL 1                                                                          ║")
print("╠═════════════════════════════════════════════════════════════════════════════════╣")
print("║ EPIC 1                                                                          ║")
print("╠═══════╦═════════════════════════╦═════════════╦══════════════════════╦══════════╣")
print("║ Id    ║ Title                   ║ Status      ║ Owner                ║ Estimate ║")
print("╠═══════╬═════════════════════════╬═════════════╬══════════════════════╬══════════╣")
print("║ #123  ║ Best Ticket             ║ Done        ║ Jaroslaw Gawel       ║ 1        ║")
print("╠═══════╬═════════════════════════╬═════════════╬══════════════════════╬══════════╣")
print("║ #123  ║ Best Ticket             ║ Done        ║ Jaroslaw Gawel       ║ 3        ║")
print("╠═══════╩═════════════════════════╩═════════════╩══════════════════════╬══════════╣")
print("║ Total                                                                ║ 4        ║")
print("╠══════════════════════════════════════════════════════════════════════╬══════════╣")
print("║ Last Total                                                           ║ 4        ║")
print("╠══════════════════════════════════════════════════════════════════════╬══════════╣")
print("║ Grand Total                                                          ║ 15       ║")
print("╚══════════════════════════════════════════════════════════════════════╩══════════╝")
"""
"""
Budget Table Template:
print("╔═════════════════════════════════╗")
print("║ CURRENT WORKLOAD                ║")
print("╠══════════════════════╦══════════╣")
print("║ Owner                ║ Estimate ║")
print("╠══════════════════════╬══════════╣")
print("║ Owner                ║ Estimate ║")
print("╠══════════════════════╬══════════╣")
print("║ Owner                ║ Estimate ║")
print("╠══════════════════════╬══════════╣")
print("║ PROJECT BUDGET       ║ Estimate ║")
print("╚══════════════════════╩══════════╝")
"""


def print_table(project: Project) -> None:
    """Prints a tables with a list of all tickets in the project"""

    """GOALS"""
    for goal_id, goal_value in project.children.items():
        goal_estimate = 0
        print("╔═════════════════════════════════════════════════════════════════════════════════╗")
        print(f"║ {add_text(goal_value.title, TextType.GOAL, str(goal_value.id))} ║")
        print("╠═════════════════════════════════════════════════════════════════════════════════╣")
        
        """EPICS"""
        epic_count = 1
        for epic_id, epic_value in goal_value.children.items():
            epic_estimate = 0
            print(f"║ {add_text(epic_value.title, TextType.EPIC, str(epic_value.id))} ║")
            print("╠═══════╦═════════════════════════╦═════════════╦══════════════════════╦══════════╣")
            print("║ Id    ║ Title                   ║ Status      ║ Owner                ║ Estimate ║")
            print("╠═══════╬═════════════════════════╬═════════════╬══════════════════════╬══════════╣")
            
            """TASKS"""
            task_count = 1
            for task_id, task_value in epic_value.children.items():
                print(f"║ {add_text(str(task_value.id), TextType.ID)} ║ {add_text(task_value.title, TextType.TITLE)} ║ {add_text(task_value.status, TextType.STATUS)} ║ {add_text(task_value.owner, TextType.OWNER)} ║ {add_text(str(task_value.estimate), TextType.ESTIMATE)} ║")
                if len(epic_value.children) > task_count:
                    print("╠═══════╬═════════════════════════╬═════════════╬══════════════════════╬══════════╣")
                else:
                    print("╠═══════╩═════════════════════════╩═════════════╩══════════════════════╬══════════╣")
                task_count += 1
                epic_estimate += task_value.estimate
                goal_estimate += task_value.estimate

            """TOTALS"""
            print(f"║ Total                                                                ║ {add_text(str(epic_estimate), TextType.ESTIMATE)} ║")
            if len(goal_value.children) > epic_count:
                print("╠══════════════════════════════════════════════════════════════════════╩══════════╣")
            else:
                print("╠══════════════════════════════════════════════════════════════════════╬══════════╣")
            epic_count += 1
        print(f"║ Grand Total                                                          ║ {add_text(str(goal_estimate), TextType.ESTIMATE)} ║")
        print("╚══════════════════════════════════════════════════════════════════════╩══════════╝\n")
    return


def print_workload(project: Project) -> None:
    """Prints a table with a list of all task owners and their current workload in the project"""
    dev_map: dict[str, int] = {}
    for goal_id, goal_value in project.children.items():
        for epic_id, epic_value in goal_value.children.items():
            for task_id, task_value in epic_value.children.items():
                if task_value.owner not in dev_map:
                    dev_map[task_value.owner] = task_value.estimate
                else:
                    dev_map[task_value.owner] += task_value.estimate

    """Print Table"""
    print("╔═════════════════════════════════╗")
    print("║ CURRENT WORKLOAD                ║")
    print("╠══════════════════════╦══════════╣")
    for key, value in dev_map.items():
        estimate = project.budget - value
        print(f"║ {add_text(key, TextType.OWNER)} ║ {add_text(str(estimate), TextType.ESTIMATE)} ║")
        print("╠══════════════════════╬══════════╣")
    print(f"║ PROJECT BUDGET       ║ {add_text(str(project.budget), TextType.ESTIMATE)} ║")
    print("╚══════════════════════╩══════════╝")
    return

def set_project_budget(project: Project) -> None:
    """
    Used to set project budget from main menu.
    The value reflects the amount of days left until the project deadline.
    """
    try:
        new_budget = int(input("New budget: "))
    except ValueError:
        print("ERROR: Invalid Budget value.\n")
        return
    else:
        project.budget = new_budget
        print(f"Project Budger set to: {project.budget} days.")
        return

