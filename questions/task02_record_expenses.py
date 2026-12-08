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
expenses = []

for i in range(5):
    category = input("Masukkan category: ").strip()
    amount = int(input("Masukkan jumlah biaya: "))

    expenses.append({
        "category": category,
        "amount": amount
    })

print(expenses)