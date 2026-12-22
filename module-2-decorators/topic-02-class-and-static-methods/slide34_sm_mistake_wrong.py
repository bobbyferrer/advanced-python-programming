# Module 2, slide 34: Using self inside a static method (wrong on purpose)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @staticmethod
    def label():
        return f"{self.name} - ₱{self.price:,.2f}"


egg = Product("Egg", 9.00)
print(egg.label())
