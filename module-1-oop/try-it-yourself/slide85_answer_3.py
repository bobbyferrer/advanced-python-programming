# Module 1, slide 85: a, b and c: which are the same object?
class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance


a = Wallet("Lito", 200.00)
b = a
b.balance = b.balance + 50
c = Wallet("Lito", 250.00)
print(a.balance, a is b, a is c, a == c)
