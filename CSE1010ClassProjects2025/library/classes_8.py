#Task 1
class Budget:
    def __init__(self, expense_type):
        self.expense_type = expense_type
        self.expenses = []

    def add_expenses(self):
            num_expenses = int(input(f"Enter number of {self.expense_type} expenses you want to add (integers only): "))
            self.expenses = []
            for i in range(num_expenses):
                exp = float(input(f"Enter expense #{i+1} (numbers only): "))
                self.expenses.append(exp)

    def get_expenses(self):
            print(f"Total money you spend on {self.expense_type} is {sum(self.expenses)}.")
            return sum(self.expenses)