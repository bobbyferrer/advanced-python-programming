# Module 1, slide 71: Add __repr__ so lists of objects are readable
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ₱{self.price:.2f}"

    def __repr__(self):
        return f"Product({self.name!r}, {self.price!r})"


shelf = [Product("Egg", 9), Product("Asin", 12)]
print(shelf[0])
print(shelf)
