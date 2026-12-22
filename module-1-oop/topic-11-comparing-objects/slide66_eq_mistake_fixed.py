# Module 1, slide 66: __eq__ crashes when compared with a different type (fixed)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name


egg = Product("Egg", 9.00)
print(egg == "Egg")
