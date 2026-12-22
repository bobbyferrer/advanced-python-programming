# Module 3, slide 13: Forgetting the parent in brackets (wrong on purpose)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class PerishableProduct:
    pass


milk = PerishableProduct("Fresh Milk", 95)
