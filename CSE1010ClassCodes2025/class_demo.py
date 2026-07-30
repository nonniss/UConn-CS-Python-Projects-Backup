from toyotaCar import toyotaCar


corolla = toyotaCar("black", "2024", "sedan")
highlander = toyotaCar("blue", "2025", "SUV")

print("Properties of corolla are: ")
corolla.get_properties()
print()
print("Properties of highlander are: ")
highlander.get_properties()