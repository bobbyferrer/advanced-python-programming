# Module 1, slide 70: print() on a list ignores your __str__
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ₱{self.price:.2f}"


shelf = [Product("Egg", 9.00), Product("Kape", 12.00)]
print(shelf[0])
print(shelf)
