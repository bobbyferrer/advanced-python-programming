# Module 1, slide 76: Sort a list of objects with key=
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


def by_price(product):
    return product.price


shelf = [Product("Kape 3-in-1", 12.00), Product("Egg", 9.00),
         Product("Pancit Canton", 15.00)]
for p in sorted(shelf, key=by_price):
    print(p.name, p.price)

cheapest = min(shelf, key=by_price)
print("Cheapest:", cheapest.name)
