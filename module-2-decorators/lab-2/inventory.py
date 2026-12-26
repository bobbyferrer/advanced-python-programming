# Lab 2 - Upgrade your sari-sari store inventory
# Start: this is the Lab 1 solution. Add the TODOs in order.


class Product:
    # TODO (Step 2): add class attributes VAT_RATE = 0.12 and count = 0

    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock
        # TODO (Step 2): add 1 to Product.count

    # TODO (Step 2): add @staticmethod peso(amount)
    # TODO (Step 3): add @classmethod from_csv(cls, line)

    def can_sell(self, qty):
        return qty > 0 and qty <= self.stock

    def sell(self, qty):
        if not self.can_sell(qty):
            return 0.0              # refuse: nothing is sold
        self.stock = self.stock - qty
        return self.price * qty

    def restock(self, qty):
        self.stock = self.stock + qty

    def stock_value(self):          # TODO (Step 4): make this a @property
        return self.price * self.stock

    # TODO (Step 4): make price a @property with a setter

    def __str__(self):              # TODO (Step 2): use Product.peso()
        return f"{self.name} - ₱{self.price:,.2f}"

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.price == other.price


# ---------- Test code: write it below this line ----------
egg = Product("Egg", 9.00, 30)
noodles = Product("Pancit Canton", 15.00, 40)
kape = Product("Kape 3-in-1", 8.00, 50)
