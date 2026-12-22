class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock


egg = Product("Egg", 9.00, 30)
noodles = Product("Pancit Canton", 15.00, 40)
kape = Product("Kape 3-in-1", 8.00, 50)

print(egg.name, egg.price, egg.stock)
print(noodles.name, noodles.price, noodles.stock)
print(kape.name, kape.price, kape.stock)
