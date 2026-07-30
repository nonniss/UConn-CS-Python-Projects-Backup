# Logic from project 1

name_of_user = input("Enter your name: ")

# print(f"Hey " + name_of_user + ", this is Budget Buddy! Your personal budgeting assistant.")
print(f"Hey {name_of_user}, this is Budget Buddy! Your personal budgeting assistant.")

# Logic from project 2 and 3 goes here
def calc_balance(income, expenses): 
    balance = income - expenses 
    return balance

# Logic from project 4 so far? Check the lecture videos later, this is code from a friend
def financial_status (balance):
    if balance > 0:
        print(f"Hey {name_of_user}, You are saving money!")
    elif balance == 0: 
        print(f"Hey {name_of_user}, You are breaking even.")
    else:
        print("**WARNING** You are overspending!")

income = float(input("What is your income? "))
expenses = float(input("What are your expenses? "))

balance = calc_balance (income, expenses)

print(f"Hey {name_of_user}, this is your balance: {balance}")


what_is_returned = financial_status(balance)
print(what_is_returned)