# Module 2, slide 34: Using self inside a static method (fixed)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def label(self):     # needs object data: use self
        return f"{self.name} - ₱{self.price:,.2f}"


egg = Product("Egg", 9.00)
print(egg.label())
