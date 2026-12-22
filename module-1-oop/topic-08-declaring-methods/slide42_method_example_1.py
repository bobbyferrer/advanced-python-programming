# Module 1, slide 42: Add three methods to Product
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def sell(self, qty):
        self.stock = self.stock - qty
        return self.price * qty  # amount to collect

    def restock(self, qty):
        self.stock = self.stock + qty

    def stock_value(self):
        return self.price * self.stock


noodles = Product("Pancit Canton", 15.00, 40)

amount = noodles.sell(5)
print(f"Collect ₱{amount:,.2f}")
print("Stock left:", noodles.stock)

noodles.restock(20)
print("After restock:", noodles.stock)
print(f"Stock value: ₱{noodles.stock_value():,.2f}")
