# Module 2, slide 26: Forgetting cls in a class method (fixed)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @classmethod
    def from_csv(cls, line):
        name, price = line.split(",")
        return cls(name, float(price))


egg = Product.from_csv("Egg,9.00")
print(egg.name, egg.price)
