class Product:
    VAT_RATE = 0.12

    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock          # goes through the stock setter

    @property
    def price_with_vat(self):
        return self.price * (1 + Product.VAT_RATE)

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, value):
        if value < 0:
            raise ValueError("Stock cannot go below 0")
        self._stock = value

    def sell(self, qty):
        self.stock = self.stock - qty   # the setter checks this too
        return self.price * qty


soap = Product("Soap", 28.50, 20)
print(f"With VAT: ₱{soap.price_with_vat:,.2f}")
soap.sell(15)
print("Stock left:", soap.stock)
soap.sell(10)                      # only 5 left!
