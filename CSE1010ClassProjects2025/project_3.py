#Logic from project 1 
name_of_user = input("Enter your name:")

print(f"Hey " + name_of_user + ", this is Budget Buddy! Your personal budgeting assistant.")

#Logic in project 2
income = input("Enter your monthly income (numbers only): ")
expenses = input("Enter your monthly expenses (numbers only):")

balance = float(income) - float(expenses)

print(f"Your balance is: ${balance:.2f}")

#Logic in project 3
if balance > 0:
    print("Great! You are saving money!")
elif balance == 0:
    print("You are breaking even.")
else:
    print("**WARNING** You are overspending!")
