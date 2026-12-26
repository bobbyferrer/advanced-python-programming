class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def can_sell(self, qty):
        return qty > 0 and qty <= self.stock

    def sell(self, qty):
        if not self.can_sell(qty):
            return 0.0              # refuse: nothing is sold
        self.stock = self.stock - qty
        return self.price * qty  # amount to collect

    def restock(self, qty):
        self.stock = self.stock + qty

    def stock_value(self):
        return self.price * self.stock

    def __str__(self):
        return f"{self.name} - ₱{self.price:,.2f}"

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.price == other.price


egg = Product("Egg", 9.00, 30)
noodles = Product("Pancit Canton", 15.00, 40)
kape = Product("Kape 3-in-1", 8.00, 50)

amount = egg.sell(6)
print(f"Sold 6 eggs. Collect ₱{amount:,.2f}")
print("Eggs left:", egg.stock)

print("Sell 100 eggs:", egg.sell(100))   # refused: only 24 left
print("Eggs left:", egg.stock)

egg.restock(12)
print("Eggs after restock:", egg.stock)
print(f"Kape stock value: ₱{kape.stock_value():,.2f}")

print("--- Price list ---")
for product in [egg, noodles, kape]:
    print(product)

other_egg = Product("Egg", 9.00, 100)
print(egg == other_egg)   # same name and price
print(egg is other_egg)   # two different objects
print(egg == noodles)


def mark_down(product, pesos):
    product.price = product.price - pesos


print("--- Passing by reference ---")
print("Before:", egg)
mark_down(egg, 1.00)
print("After:", egg)


class Customer:
    def __init__(self, name, limit=300.00):
        self.name = name
        self.limit = limit
        self.balance = 0.0      # every customer starts with no debt

    def buy_on_credit(self, product, qty):
        cost = product.price * qty
        if self.balance + cost > self.limit:
            return False        # over the credit limit
        if not product.can_sell(qty):
            return False        # not enough stock
        self.balance = self.balance + product.sell(qty)
        return True

    def pay(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance = self.balance - amount
        return True

    def __str__(self):
        return f"{self.name} owes ₱{self.balance:,.2f}"


print("--- Store credit ---")
rice = Product("Rice (1 kg)", 52.00, 10)
ana = Customer("Ana")
print(ana.buy_on_credit(rice, 5), rice.stock)
print(ana.buy_on_credit(rice, 1), rice.stock)
print(ana)
print(ana.pay(500.00), ana.pay(100.00))
print(ana)

ben = Customer("Ben", 1000.00)
print(ben.buy_on_credit(rice, 8), rice.stock)
print(ben)
