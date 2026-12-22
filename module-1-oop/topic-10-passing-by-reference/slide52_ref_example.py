# Module 1, slide 52: Two names, one e-wallet
class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance


gcash = Wallet("Ana", 500.00)
same = gcash               # a second name, NOT a copy

same.balance = same.balance - 13.00

print(gcash.balance)
print(same.balance)
print(gcash is same)
