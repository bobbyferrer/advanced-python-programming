# Module 1, slide 73: A Store class that holds a list of Product objects
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def value(self):
        return self.price * self.stock


class Store:
    def __init__(self, owner):
        self.owner = owner
        self.products = []          # a Store HAS products

    def add(self, product):
        self.products.append(product)

    def total_value(self):
        total = 0
        for product in self.products:
            total = total + product.value()
        return total


store = Store("Nena")
store.add(Product("Egg", 9.00, 30))
store.add(Product("Pancit Canton", 15.00, 40))

print(len(store.products), "products")
print(f"Total: ₱{store.total_value():,.2f}")

egg = store.products[0]
egg.stock = egg.stock - 6           # sold 6 eggs
print(f"Total: ₱{store.total_value():,.2f}")
