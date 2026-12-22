# Module 1, slide 57: Thinking = makes a copy of an object (fixed)
class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance


ana = Wallet("Ana", 500.00)
ben = Wallet("Ben", 0.00)  # its own object
print(ana.owner, ana.balance)
print(ben.owner, ben.balance)
