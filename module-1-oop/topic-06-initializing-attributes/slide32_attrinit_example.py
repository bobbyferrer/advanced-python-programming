# Module 1, slide 32: An e-wallet that starts with everything it needs
class Wallet:
    def __init__(self, owner, balance=0.0):
        self.owner = owner          # 1. parameter
        self.balance = balance      # 2. default
        self.history = []           # 3. fixed start
        self.label = f"{owner}'s wallet"    # 4. built


w = Wallet("Ana", 500.0)
print(w.owner, w.balance)
print(w.history)
print(w.label)
