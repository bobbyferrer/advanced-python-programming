class Product:
    VAT_RATE = 0.12      # class attribute: shared by all products
    count = 0            # how many products were made

    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock
        Product.count = Product.count + 1

    @staticmethod
    def peso(amount):
        return f"₱{amount:,.2f}"

    def can_sell(self, qty):
        return qty > 0 and qty <= self.stock

    def sell(self, qty):
        if not self.can_sell(qty):
            return 0.0              # refuse: nothing is sold
        self.stock = self.stock - qty
        return self.price * qty

    def restock(self, qty):
        self.stock = self.stock + qty

    def stock_value(self):
        return self.price * self.stock

    def __str__(self):
        return f"{self.name} - {Product.peso(self.price)}"

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.price == other.price


egg = Product("Egg", 9.00, 30)
noodles = Product("Pancit Canton", 15.00, 40)
kape = Product("Kape 3-in-1", 8.00, 50)

print("Products made:", Product.count)
print(egg)
print(Product.peso(1450))
with_vat = egg.price * (1 + Product.VAT_RATE)
print("Egg with VAT:", Product.peso(with_vat))
