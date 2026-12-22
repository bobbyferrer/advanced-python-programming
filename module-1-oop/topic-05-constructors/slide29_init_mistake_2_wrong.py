# Module 1, slide 29: Leaving out a value the constructor needs (wrong on purpose)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


noodles = Product("Pancit Canton")  # no price
