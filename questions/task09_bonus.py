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
expenses = []

def add_expense(expenses: list):
   category = input("Category: ")
   amount = int(input("Amount: "))
   expenses.append({"category": category, "amount": amount})
   print("\nExpense added successfully!\n")

def show_expenses(expenses: list):
   if not expenses:
      print("\nNo expenses to show.\n")
      return
   print(f"NO {'Category':<20} {'Amount':>10}")
   for i in range(len(expenses)):
      exp = expenses[i]
      print(f"{i + 1}. {exp['category']:<20} {exp['amount']:>10}")
   print("\n")

def calculate_total(expenses: list):
   total = 0
   for expense in expenses:
      total += expense["amount"]
   return total

def search_expense(expenses: list):
   category_input = input("Enter a category: ")
   expenses_found = [expense for expense in expenses if expense["category"].lower() == category_input.lower()]

   if expenses_found:
      for expense in expenses_found:
         print(f"{expense['category']} : Rp{expense['amount']}")
   else:
      print("Expense not found.")
   print("\n")

def save_expenses(expenses: list):
   file_path = "../data/expenses_bonus.txt"
   with open(file_path, "w") as file:
      for expense in expenses:
         file.write(f"{expense['category']},{expense['amount']}\n")
   print("Expenses successfully saved.\n")

def show_menu(expenses: list):
   print("========== Expense Tracker ==========")
   print("1. Add Expense")
   print("2. View Expenses")
   print("3. Calculate Total Expense")
   print("4. Search Expense")
   print("5. Save Expenses")
   print("6. Exit")

   choice = input("\nChoose: ")

   if choice == "1":
      add_expense(expenses)
   elif choice == "2":
      show_expenses(expenses)
   elif choice == "3":
      total = calculate_total(expenses)
      print(f"\nTotal Expense: Rp{total}\n")
   elif choice == "4":
      search_expense(expenses)
   elif choice == "5":
      save_expenses(expenses)
   elif choice == "6":
      print("Exiting the application.")
      return False
   else:
      print("Invalid choice.")

   show_menu(expenses)

show_menu(expenses)