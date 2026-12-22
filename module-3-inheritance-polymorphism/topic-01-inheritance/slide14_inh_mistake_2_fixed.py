# Module 3, slide 14: Writing the child before the parent (fixed)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class PerishableProduct(Product):
    pass


print(PerishableProduct("Yogurt", 45).name)
