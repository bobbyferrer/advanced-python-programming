# Module 3, slide 10: PerishableProduct inherits everything from Product
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ₱{self.price:.2f}"


class PerishableProduct(Product):
    def is_cold_item(self):
        return True


milk = PerishableProduct("Fresh Milk", 95)
print(milk)
print(milk.name, milk.price)
print(milk.is_cold_item())
