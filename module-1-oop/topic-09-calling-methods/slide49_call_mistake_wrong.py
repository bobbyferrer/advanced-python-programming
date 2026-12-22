# Module 1, slide 49: Forgetting the () when you call a method (wrong on purpose)
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def stock_value(self):
        return self.price * self.stock


egg = Product("Egg", 9.00, 30)
print(egg.stock_value)
