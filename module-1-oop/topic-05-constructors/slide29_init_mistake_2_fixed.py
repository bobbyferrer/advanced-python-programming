# Module 1, slide 29: Leaving out a value the constructor needs (fixed)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


noodles = Product("Pancit Canton", 15.00)
print(noodles.name, noodles.price)
