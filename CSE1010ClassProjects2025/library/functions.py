# Logic from project 2 and 3
def calc_balance(income, expenses): 
    balance = income - expenses 
    return balance

# Logic from project 4
def financial_status(balance, name_of_user):
    if balance > 0:
        print(f"Hey {name_of_user}, You are saving money!")
    elif balance == 0: 
        print(f"Hey {name_of_user}, You are breaking even.")
    else:
        print(f"Hey {name_of_user}, **WARNING** You are overspending!")