"""
=========================================
Task 7 - Functions
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Refactor your code by creating the following functions.

Required functions:

- show_expenses(expenses)
- calculate_total(expenses)
- highest_expense(expenses)

Call all functions in your program and display their outputs.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below


def show_expenses(expenses):
    for number, expense in enumerate(expenses, start=1):
        print(f"{number:<3} {expense['category']:<25} {expense['amount']:<10}")


def calculate_total(expenses):
    return sum(expense["amount"] for expense in expenses)


def highest_expense(expenses):
    return max(expenses, key=lambda x: x["amount"])


show_expenses(expenses)

total = calculate_total(expenses)
print(f"Total Expense: Rp{total}")

highest = highest_expense(expenses)
print("Highest Expense")
print(f"Category : {highest['category']}")
print(f"Amount   : Rp{highest['amount']}")
