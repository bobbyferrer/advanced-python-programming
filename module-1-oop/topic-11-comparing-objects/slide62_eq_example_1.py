# Module 1, slide 62: Write __eq__ so equal data means equal products
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        same_name = self.name == other.name
        same_price = self.price == other.price
        return same_name and same_price


a = Product("Egg", 9.00)
b = Product("Egg", 9.00)
c = Product("Egg", 9.50)
print(a == b, a == c, a is b)
print(a == "Egg")
