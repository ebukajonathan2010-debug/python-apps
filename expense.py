import os

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
RESET = "\033[0m"

expenses = []
budget = 0

if os.path.exists("expenses.txt"):
    with open("expenses.txt", "r") as file:
        expenses = file.read().splitlines()

if os.path.exists("budget.txt"):
    with open("budget.txt", "r") as file:
        budget = int(file.read())

def save():
    with open("expenses.txt", "w") as file:
        for e in expenses:
            file.write(e + "\n")

def get_total():
    total = 0
    for e in expenses:
        total = total + int(e.split(" - ")[1])
    return total

def check_budget():
    if budget > 0:
        total = get_total()
        if total > budget:
            print(RED + f"WARNING! You don pass budget! Spent ₦{total:,} / Budget ₦{budget:,}" + RESET)
        else:
            print(YELLOW + f"Budget: ₦{total:,} / ₦{budget:,} - Remaining ₦{budget - total:,}" + RESET)

def show_expenses():
    if len(expenses) == 0:
        print(YELLOW + "No expenses yet." + RESET)
    else:
        for i, e in enumerate(expenses, 1):
            parts = e.split(" - ")
            name = parts[0]
            amount = parts[1]
            category = parts[2] if len(parts) > 2 else "Other"
            date = parts[3] if len(parts) > 3 else "No date"
            print(i, "-", name, "- ₦" + f"{int(amount):,}", "[" + category + "]", "(" + date + ")")

while True:
    print(CYAN + "\n--- EXPENSE TRACKER ---" + RESET)
    print(BLUE + "1." + RESET + " Add expense")
    print(BLUE + "2." + RESET + " View expenses")
    print(BLUE + "3." + RESET + " Total spent")
    print(BLUE + "4." + RESET + " Delete expense")
    print(BLUE + "5." + RESET + " Total by category")
    print(BLUE + "6." + RESET + " Set budget")
    print(BLUE + "7." + RESET + " Exit")

    choice = input(YELLOW + "Choose 1-7: " + RESET)

    if choice == "1":
        name = input("What did you buy? ")
        amount = input("Amount: ")
        print("Category: Food, Transport, Data, Shopping, Other")
        category = input("Category: ")
        date = input("Date (example 25 Dec) or press Enter to skip: ")
        if date == "":
            date = "No date"
        if category == "":
            category = "Other"
        expenses.append(name + " - " + amount + " - " + category + " - " + date)
        save()
        print(GREEN + "Added: " + name + RESET)
        check_budget()

    elif choice == "2":
        show_expenses()

    elif choice == "3":
        print(GREEN + f"Total spent: ₦{get_total():,}" + RESET)
        check_budget()

    elif choice == "4":
        show_expenses()
        number = int(input("Delete which number? "))
        removed = expenses.pop(number - 1)
        save()
        print(RED + "Deleted: " + removed + RESET)

    elif choice == "5":
        totals = {}
        for e in expenses:
            parts = e.split(" - ")
            amount = int(parts[1])
            category = parts[2] if len(parts) > 2 else "Other"
            if category in totals:
                totals[category] = totals[category] + amount
            else:
                totals[category] = amount
        print(CYAN + "\n--- BY CATEGORY ---" + RESET)
        for category, amount in totals.items():
            print(category + ": ₦" + f"{amount:,}")

    elif choice == "6":
        budget = int(input("Enter your budget: "))
        with open("budget.txt", "w") as file:
            file.write(str(budget))
        print(GREEN + f"Budget set to ₦{budget:,}" + RESET)
        check_budget()

    elif choice == "7":
        print(CYAN + "Bye!" + RESET)
        break

    else:
        print(RED + "Invalid choice." + RESET)
