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

    @classmethod
    def from_csv(cls, line):
        name, price, stock = line.split(",")
        return cls(name.strip(), float(price), int(stock))

    def can_sell(self, qty):
        return qty > 0 and qty <= self.stock

    def sell(self, qty):
        if not self.can_sell(qty):
            return 0.0              # refuse: nothing is sold
        self.stock = self.stock - qty
        return self.price * qty

    def restock(self, qty):
        self.stock = self.stock + qty

    @property
    def stock_value(self):
        return self.price * self.stock

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value

    def __str__(self):
        return f"{self.name} - {Product.peso(self.price)}"

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.price == other.price


egg = Product("Egg", 9.00, 30)
noodles = Product("Pancit Canton", 15.00, 40)
kape = Product("Kape 3-in-1", 8.00, 50)

lines = ["Sardines,24.50,36", "Soap,28.50,20", "Rice (1 kg),52.00,50"]
loaded = []
for line in lines:
    loaded.append(Product.from_csv(line))

for product in loaded:
    print(product, "| stock:", product.stock)
print("Products made:", Product.count)

print(f"Egg stock value: {Product.peso(egg.stock_value)}")
egg.price = 9.50          # goes through the setter
print(egg)
egg.price = -5            # refused: raises ValueError
