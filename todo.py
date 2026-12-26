import os

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
RESET = "\033[0m"

tasks = []

if os.path.exists("tasks.txt"):
    with open("tasks.txt", "r") as file:
        tasks = file.read().splitlines()

def save():
    with open("tasks.txt", "w") as file:
        for t in tasks:
            file.write(t + "\n")

def show_tasks():
    if len(tasks) == 0:
        print(YELLOW + "No tasks yet." + RESET)
    else:
        for i, task in enumerate(tasks, 1):
            if task.startswith("[x]"):
                print(GREEN + str(i) + " - " + task + RESET)
            else:
                print(str(i) + " - " + task)

while True:
    print(CYAN + "\n--- TO-DO APP ---" + RESET)
    print(BLUE + "1." + RESET + " Add task")
    print(BLUE + "2." + RESET + " View tasks")
    print(BLUE + "3." + RESET + " Mark as done")
    print(BLUE + "4." + RESET + " Delete task")
    print(BLUE + "5." + RESET + " Clear completed")
    print(BLUE + "6." + RESET + " Edit task")
    print(BLUE + "7." + RESET + " Exit")

    choice = input(YELLOW + "Choose 1-7: " + RESET)

    if choice == "1":
        task = input("Enter task: ")
        date = input("Date (example 26 Dec) or press Enter to skip: ")
        if date == "":
            tasks.append("[ ] " + task)
        else:
            tasks.append("[ ] " + task + " (" + date + ")")
        save()
        print(GREEN + "Added: " + task + RESET)

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        show_tasks()
        number = int(input("Done which number? "))
        tasks[number - 1] = tasks[number - 1].replace("[ ]", "[x]")
        save()
        print(GREEN + "Marked done!" + RESET)

    elif choice == "4":
        show_tasks()
        number = int(input("Delete which number? "))
        removed = tasks.pop(number - 1)
        save()
        print(RED + "Deleted: " + removed + RESET)

    elif choice == "5":
        before = len(tasks)
        tasks = [t for t in tasks if not t.startswith("[x]")]
        save()
        print(YELLOW + "Cleared " + str(before - len(tasks)) + " completed task(s)." + RESET)

    elif choice == "6":
        show_tasks()
        number = int(input("Edit which number? "))
        old = tasks[number - 1]

        # Keep [ ] or [x]
        status = old[:3] if old.startswith("[") else "[ ]"
        new_task = input("New task: ")
        date = input("New date or press Enter to skip: ")

        if date == "":
            tasks[number - 1] = status + " " + new_task
        else:
            tasks[number - 1] = status + " " + new_task + " (" + date + ")"

        save()
        print(GREEN + "Edited!" + RESET)

    elif choice == "7":
        print(CYAN + "Bye!" + RESET)
        break

    else:
        print(RED + "Invalid choice." + RESET)
