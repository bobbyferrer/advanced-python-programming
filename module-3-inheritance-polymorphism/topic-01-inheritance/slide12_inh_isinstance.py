# Module 3, slide 12: Check the family: isinstance() and issubclass()
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class PerishableProduct(Product):
    pass


egg = Product("Egg", 9)
milk = PerishableProduct("Fresh Milk", 95)

print(isinstance(milk, PerishableProduct))
print(isinstance(milk, Product))
print(isinstance(egg, PerishableProduct))
print(issubclass(PerishableProduct, Product))
