import os 
from library import functions
from library.classes_10 import Budget

os.system('cls' if os.name == 'nt' else 'clear')

name = input("Enter your name: ")

print(f"\nHey {name}, this is BudgetBuddy! Your personal Budgeting Assistant.")

# Input validation for income
while True:
    try:
        income = float(input("Enter your monthly income (only numbers): "))
        break
    except ValueError:
        print("Invalid input! Please enter numbers only.")

total_expenses = []

grocery = Budget("Grocery")
car = Budget("Car")

grocery.add_expenses()
car.add_expenses()

exp_grocery = grocery.get_expenses()
total_expenses.append(exp_grocery)

total_expenses.append(car.get_expenses())

bal = functions.calc_balance(income, sum(total_expenses))

functions.financial_status(bal, name)

# Display the grocery expenses list
print("\nYour Grocery Expenses:")
grocery.get_expenses_list()

# Display the car expenses list
print("\nYour Car Expenses:")
car.get_expenses_list()