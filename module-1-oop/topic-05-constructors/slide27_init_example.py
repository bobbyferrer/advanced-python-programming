# Module 1, slide 27: Every product starts with a name, a price and stock
class Product:
    def __init__(self, name, price, stock):
        self.name = name    # save each value
        self.price = price  # on the new object
        self.stock = stock


noodles = Product("Pancit Canton", 15.00, 40)
soap = Product("Bath Soap", 28.50, 12)

print(noodles.name, noodles.price, noodles.stock)
print(soap.name, soap.price, soap.stock)
