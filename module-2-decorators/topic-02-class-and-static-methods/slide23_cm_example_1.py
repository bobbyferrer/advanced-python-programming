# Module 2, slide 23: Make a product from one line of a supplier’s list
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    @classmethod
    def from_csv(cls, line):
        name, price, stock = line.split(",")
        return cls(name, float(price), int(stock))


egg = Product.from_csv("Egg,9.00,30")
print(egg.name, egg.price, egg.stock)
print(type(egg).__name__)
