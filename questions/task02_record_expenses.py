"""
=========================================
Task 2 - Record Expenses
=========================================

Create a program that asks the user to enter
5 expenses.

Each expense consists of:

- Category
- Amount

Store all expenses inside a list of dictionaries.

Example:

expenses = [
    {
        "category": "Food and Beverage",
        "amount": 50000
    }
]
"""

# Write your solution below

remaining_expenses = 5
expenses = []
counter = 1

while remaining_expenses > 0:
    print(f"========= Expense {counter} ==========:")
    category = input("Enter an expense category: ").strip()
    amount = float(input("Enter the expense amount: "))

    expense = {"category": category, "amount": amount}

    expenses.append(expense)
    remaining_expenses -= 1
    counter += 1

print("Expenses recorded:")
for expense_list in expenses:
    print(f"Category: {expense_list['category']}, Amount: {expense_list['amount']}")
