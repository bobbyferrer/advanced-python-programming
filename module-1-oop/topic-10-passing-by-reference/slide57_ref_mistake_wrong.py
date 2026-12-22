# Module 1, slide 57: Thinking = makes a copy of an object (wrong on purpose)
class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance


ana = Wallet("Ana", 500.00)
ben = ana          # NOT a copy
ben.owner = "Ben"
ben.balance = 0.00
print(ana.owner, ana.balance)
