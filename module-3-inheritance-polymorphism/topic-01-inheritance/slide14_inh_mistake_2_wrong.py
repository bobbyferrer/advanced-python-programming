# Module 3, slide 14: Writing the child before the parent (wrong on purpose)
class PerishableProduct(Product):
    pass


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
