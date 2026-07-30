class Budget:
    def __init__(self, expense_type):
        self.expense_type = expense_type
        self.expenses = {}  # Changed to dictionary to store type: cost pairs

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
                # Store in dictionary with type as key and cost as value
                self.expenses[type] = float(exp)
                i += 1  # Only increment if input was valid
            except:
                print()
                print(" **ERROR** ")
                print("Wrong input. Enter valid entry like Milk 10")
                print()
                # Don't increment i, so user tries this expense again
        
        # Write to file immediately after collecting all expenses for this category!!
        self.write_to_file()

    def write_to_file(self):
        """Write expenses to file in the specified format"""
        with open("expenses_10.txt", "a") as file:
            file.write(f"{self.expense_type}\n")
            for item, cost in self.expenses.items():
                file.write(f"{item} : ${cost:.2f}\n")
            file.write("\n")  # Add blank line after each category

    def get_expenses(self):
        total = sum(self.expenses.values())
        print(f"Total money you spent on {self.expense_type} is {total}.")
        return total

    def get_expenses_list(self):
        print(f"Money you spent on {self.expense_type} are:")
        for item, cost in self.expenses.items():
            print(f"{item} : {cost}")