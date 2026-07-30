class Budget:
    def __init__(self, expense_type):
        self.expense_type = expense_type
        self.expenses = []
        self.categories = []

    def add_expenses(self):
        while True:
            try:
                num_expenses = int(input(f"Enter number of {self.expense_type} expenses you want to add (integers only): "))
                break
            except:
                print(" **ERROR** ")
                print("Wrong input. Enter INTEGERS only!")
                print()

        print('Enter expenses in "Type Cost" format. For e.g., Milk 10')
        i = 0
        while i < num_expenses:
            try:
                type, exp = input(f"Enter expense #{i+1}: ").split()
                self.expenses.append(float(exp))
                self.categories.append(type)
                i += 1  # Only increment if input was valid
            except:
                print()
                print(" **ERROR** ")
                print("Wrong input. Enter valid entry like Milk 10")
                print()
                # Don't increment i, so user tries this expense again

    def get_expenses(self):
        print(f"Total money you spent on {self.expense_type} is {sum(self.expenses)}.")
        return sum(self.expenses)

    def get_expenses_list(self):
        print(f"Money you spent on {self.expense_type} are:")
        for i in range(len(self.expenses)):
            print(f"{self.categories[i]} : {self.expenses[i]}")