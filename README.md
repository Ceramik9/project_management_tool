This is a simple project management tool built with python 3.14.6.

- The tool is used to create nested ticket structure GOAL -> EPIC -> TASK.
- Start with creating some GOALS then assign EPICS to GOALS and TASKS to EPICS.
- Follow the instructions to create each ticket type.
- Once the tickets are created you can save and load your data from Main Menu.
- The tool uses days as the budget. You can set your project budget from main menu.
- Each task has the "estimate" value which is used to calculate project workload.
- Use "Print project table" and "Print workload table" to print those to the console.
- The project table for each goal with corresponding tasks.
- The workload table helps to visualise current spread of tasks between all task owners. It uses project budget to calculate if any task owner has more tasks assigned then they can get done in assigned budget. If the number next to the name is "3" it means this person should finish their tasks 3 days before the deadline. Any negative number will indicate that the person has too many tasks assigned and they won't be able to complete them before the end of the deadline based on the estimates on those tasks.
