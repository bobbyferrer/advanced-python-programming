class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def sell(self, qty):
        self.stock = self.stock - qty
        return self.price * qty

    def stock_value(self):
        return self.price * self.stock


class Store:
    def __init__(self, name):
        self.name = name
        self.products = []      # a list of Product objects

    def add(self, product):
        self.products.append(product)

    def total_value(self):
        total = 0
        for product in self.products:
            total = total + product.stock_value()
        return total


egg = Product("Egg", 9.00, 30)
kape = Product("Kape 3-in-1", 8.00, 50)

store = Store("Nena's Store")
store.add(egg)
store.add(kape)
print(f"{store.name}: ₱{store.total_value():,.2f}")

egg.sell(10)      # change egg OUTSIDE the store...
print(f"After selling 10 eggs: ₱{store.total_value():,.2f}")
print(store.products[0] is egg)   # ...the store sees it too
