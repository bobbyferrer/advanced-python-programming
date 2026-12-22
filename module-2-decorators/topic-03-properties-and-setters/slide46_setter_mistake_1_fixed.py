# Module 2, slide 46: The setter assigns to itself (no underscore) (fixed)
class Wallet:
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        self._balance = value  # real storage


gcash = Wallet()
gcash.balance = 500.00
print(gcash.balance)
