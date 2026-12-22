# Module 3, slide 41: Share protected data safely: a read-only property
class Wallet:
    def __init__(self, balance):
        self._balance = balance     # protected: internal

    @property
    def balance(self):              # public, read-only
        return self._balance

    def pay(self, amount):          # change it only here
        if amount > self._balance:
            raise ValueError("Not enough balance")
        self._balance -= amount


ana = Wallet(1000)
ana.pay(250)
print(ana.balance)
ana.balance = 5000
