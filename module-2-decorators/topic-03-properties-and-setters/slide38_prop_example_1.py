# Module 2, slide 38: Stock value and “out of stock” as properties
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    @property
    def stock_value(self):
        return self.price * self.stock

    @property
    def is_out_of_stock(self):
        return self.stock == 0


noodles = Product("Pancit Canton", 15.00, 40)
print(noodles.stock_value)        # no ()
noodles.stock = 0
print(noodles.stock_value, noodles.is_out_of_stock)
