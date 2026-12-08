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
    for expense in expenses:
        print(f"{expense['category']} : Rp{expense['amount']}")

def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return total

def highest_expense(expenses):
    max_expense = 0
    for expense in expenses:
        if expense["amount"] > max_expense:
            max_expense = expense["amount"]
            highest = expense
    return highest

show_expenses(expenses)
print(f"\nTotal Expense: Rp{calculate_total(expenses)}\n")
highest = highest_expense(expenses)
print(f"Highest Expense {highest['category']} : Rp{highest['amount']}")