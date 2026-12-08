"""
=========================================
Bonus Task - Expense Tracker Application
=========================================

Congratulations!

Now it's time to combine everything you've learned.

Create a complete Expense Tracker application using the
functions you implemented in the previous tasks.

Your application should display the following menu:

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose:

-----------------------------------------

Requirements

1. Store all expenses in a list.
2. Implement the following functions:

- add_expense(expenses)
- show_expenses(expenses)
- calculate_total(expenses)
- search_expense(expenses)
- save_expenses(expenses)

3. Use a loop so the menu keeps appearing until the user
   chooses Exit.

4. Call the appropriate function based on the user's menu choice.

5. Validate the expense category using the following options:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

6. Save all expenses to:

data/expenses.txt

-----------------------------------------

Example

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose: 1

Category: Food and Beverage
Amount: 50000

Expense added successfully!

-----------------------------------------

This task combines all concepts from Week 1:

✓ Variables
✓ Data Types
✓ Collections
✓ Conditional Statements
✓ Loops
✓ Functions
✓ File Handling
"""

from pathlib import Path

FILE_PATH = Path(__file__).resolve().parents[1] / "data" / "expenses.txt"

CATEGORIES = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]

CATEGORY_LOOKUP = {name.casefold(): name for name in CATEGORIES}


def load_expenses():
    expenses = []

    if FILE_PATH.exists():
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line:
                    category, amount = line.split(",")
                    expenses.append(
                        {"category": category.strip(), "amount": int(amount)}
                    )

    return expenses


def save_expenses(expenses):
    FILE_PATH.parent.mkdir(exist_ok=True)

    with open(FILE_PATH, "a+", encoding="utf-8") as file:
        file.seek(0)
        existing = file.read()

        if existing and not existing.endswith("\n"):
            file.write("\n")

        for expense in expenses:
            file.write(f"{expense['category']},{expense['amount']}\n")


def add_expense(expenses):
    print(f"========= Expense {len(expenses) + 1} =========")

    entered_category = input("Category: ").strip()
    category = CATEGORY_LOOKUP.get(entered_category.casefold())

    if category is None:
        print("Invalid category!")
        print("Valid categories:", ", ".join(CATEGORIES))
        return

    try:
        amount = int(input("Amount: "))
    except ValueError:
        print("Enter a whole number, for example 50000.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    save_expenses([{"category": category, "amount": amount}])
    print("Expense added successfully!")
    print(f"Saved to {FILE_PATH}")


def show_expenses(expenses):
    print(f"{'No':<4}{'Category':<28}{'Amount':>10}")

    for number, expense in enumerate(expenses, start=1):
        print(f"{number:<4}{expense['category']:<28}{expense['amount']:>10}")


def calculate_total(expenses):
    return sum(expense["amount"] for expense in expenses)


def search_expense(expenses):
    category = input("Category to search: ").strip().casefold()
    found = False

    for expense in expenses:
        if expense["category"].casefold() == category:
            print(f"{expense['category']} : Rp{expense['amount']}")
            found = True

    if not found:
        print("Expense not found.")


def main():
    while True:
        print("""
========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit
""")
        choice = input("Choose: ").strip()

        if choice == "1":
            add_expense(load_expenses())
        elif choice == "2":
            show_expenses(load_expenses())
        elif choice == "3":
            print(f"Total Expense: Rp{calculate_total(load_expenses())}")
        elif choice == "4":
            search_expense(load_expenses())
        elif choice == "5":
            print(f"{len(load_expenses())} expenses already saved in {FILE_PATH}")
        elif choice == "6":
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
