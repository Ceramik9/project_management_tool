import sys
from ticket import create_ticket, Project
from save_load import save_data, load_data
from tables import print_table, set_project_budget, print_workload


"""Creates project root"""
project = Project(1, 0, {})


def main() -> None:
    """Main loop"""
    while True:
        main_menu()
    return


def main_menu() -> None:
    print(
    """
    Main Menu:
        - Load data - [l]
        - Save data - [s]
        - Create ticket - [c]
        - Print projet table - [t1]
        - Print workload table - [t2]
        - Set project budget - [b]
        - Quit - [q]
    """
    )
    selection = input()
    global project
    match selection:
        case "l":
            project = load_data()
            print("Data successfully loaded from data.json.")
            return
        case "s":
            save_data(project)
            print("Data successfully saved to data.json.")
            return
        case "c":
            create_ticket(project)
            return
        case "t1":
            print_table(project)
            return
        case "t2":
            print_workload(project)
            return
        case "b": # add check for invalid value!!!!
            set_project_budget(project)
            return
        case "q":
            sys,exit()
        case _:
            print("ERROR: Invalid selection.")
            return


main()


