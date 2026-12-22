# Module 2, slide 44: An e-wallet whose balance can never go negative
class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance     # goes through the setter

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value


gcash = Wallet("Ana", 500.00)
gcash.balance = gcash.balance - 13.00
print(gcash.balance)
gcash.balance = -50
