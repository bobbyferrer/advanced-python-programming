# Module 2, slide 26: Forgetting cls in a class method (wrong on purpose)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @classmethod
    def from_csv(line):          # cls is missing
        name, price = line.split(",")
        return Product(name, float(price))


egg = Product.from_csv("Egg,9.00")
