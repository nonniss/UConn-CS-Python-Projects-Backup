#Task 1 

import os 
from library import functions

os.system('cls' if os.name == 'nt' else 'clear')
name = input ("Enter your name: ")
os.system('cls' if os.name == 'nt' else 'clear')

print(f"Hey {name}, this is BudgetBuddy! Your personal Budgeting Assistant.")
income = float(input("Enter your monthly income (only numbers): "))

expenses = [13.4, 15, 234, 1224.3]

#Task 2
balance = functions.calc_balance(income, sum(expenses))

functions.financial_status(balance)
