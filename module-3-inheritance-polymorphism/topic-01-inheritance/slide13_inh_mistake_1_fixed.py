# Module 3, slide 13: Forgetting the parent in brackets (fixed)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class PerishableProduct(Product):
    pass


milk = PerishableProduct("Fresh Milk", 95)
print(milk.name)
