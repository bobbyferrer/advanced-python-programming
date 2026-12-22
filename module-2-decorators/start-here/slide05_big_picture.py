# Module 2, slide 5: By the end, your Product class will look like this
class Product:
    VAT_RATE = 0.12             # Topic 1

    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    @classmethod                # Topic 2
    def from_csv(cls, line): ...

    @staticmethod               # Topic 2
    def peso(amount): ...

    @property                   # Topic 3
    def stock_value(self): ...
