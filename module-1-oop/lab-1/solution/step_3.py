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


egg = Product("Egg", 9.00, 30)
noodles = Product("Pancit Canton", 15.00, 40)
kape = Product("Kape 3-in-1", 8.00, 50)

amount = egg.sell(6)
print(f"Sold 6 eggs. Collect ₱{amount:,.2f}")
print("Eggs left:", egg.stock)

egg.restock(12)
print("Eggs after restock:", egg.stock)
print(f"Kape stock value: ₱{kape.stock_value():,.2f}")
