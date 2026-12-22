# Module 2, slide 40: Calling a property with () (wrong on purpose)
class Product:
    def __init__(self, price, stock):
        self.price = price
        self.stock = stock

    @property
    def stock_value(self):
        return self.price * self.stock


noodles = Product(15.00, 40)
print(noodles.stock_value())
