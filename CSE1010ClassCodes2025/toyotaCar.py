class toyotaCar:
    def __init__(self, color, model, type):
        self.car_color = color
        self.car_model = model
        self.car_type = type

    def get_properties(self):
            print(f"color: {self.car_color}")
            print(f"model: {self.car_model}")
            print(f"type: {self.car_type}")

    def forward(self):
            pass

    def reverse(self):
            print("Car is moving backwards!")

corolla = toyotaCar("black", "2024", "sedan")
highlander = toyotaCar("blue", "2025", "SUV")

print("Properties of corolla are: ")
corolla.get_properties()
print()
print("Properties of highlander are: ")
highlander.get_properties()