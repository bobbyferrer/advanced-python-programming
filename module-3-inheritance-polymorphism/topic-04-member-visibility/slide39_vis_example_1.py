# Module 3, slide 39: One underscore: a polite “please don’t”
class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner          # public
        self._balance = balance     # "internal, please"

    def pay(self, amount):
        self._balance = self._balance - amount


gcash = Wallet("Ana", 500.0)
gcash.pay(13.0)
print(gcash.owner)
print(gcash._balance)     # works, but don't do this
