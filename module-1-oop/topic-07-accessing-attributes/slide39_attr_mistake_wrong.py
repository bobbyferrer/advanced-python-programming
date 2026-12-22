# Module 1, slide 39: A typo in an attribute name (wrong on purpose)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


coke = Product("Coke Mismo", 20.00)
print(coke.prce)  # typo
