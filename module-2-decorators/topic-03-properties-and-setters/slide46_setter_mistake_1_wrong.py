# Module 2, slide 46: The setter assigns to itself (no underscore) (wrong on purpose)
class Wallet:
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        self.balance = value   # no underscore!


gcash = Wallet()
gcash.balance = 500.00
