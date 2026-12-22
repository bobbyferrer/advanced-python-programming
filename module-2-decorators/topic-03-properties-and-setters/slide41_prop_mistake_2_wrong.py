# Module 2, slide 41: Assigning to a read-only property (wrong on purpose)
class Product:
    def __init__(self, price, stock):
        self.price = price
        self.stock = stock

    @property
    def stock_value(self):
        return self.price * self.stock


noodles = Product(15.00, 40)
noodles.stock_value = 1000
