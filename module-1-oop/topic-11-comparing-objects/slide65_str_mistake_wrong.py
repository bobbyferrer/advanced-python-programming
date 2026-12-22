# Module 1, slide 65: Printing inside __str__ instead of returning (wrong on purpose)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        print(f"{self.name} - ₱{self.price:.2f}")


egg = Product("Egg", 9.00)
print(egg)
