import os 
from library import functions

os.system('cls' if os.name == 'nt' else 'clear')
name = input ("Enter your name: ")
os.system('cls' if os.name == 'nt' else 'clear')

print(f"Hey {name}, this is BudgetBuddy! Your personal Budgeting Assistant.")
income = float(input("Enter your monthly income (only numbers): "))

num_expenses = int(input("Enter number of expenses you want to add (integer only): "))

expenses = []

for i in range(num_expenses):
    exp = float(input(f"Enter expense #{i+1} (numbers only): "))
    expenses.append(exp)

bal = functions.calc_balance(income, sum(expenses))

functions.financial_status(bal)