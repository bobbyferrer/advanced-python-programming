# Module 1, slide 56: Replacing a parameter does not change the caller
class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance


def reset(wallet):
    wallet = Wallet("Temp", 0.00)  # a NEW object
    print("Inside:", wallet.owner, wallet.balance)


ana = Wallet("Ana", 500.00)
reset(ana)
print("Outside:", ana.owner, ana.balance)
