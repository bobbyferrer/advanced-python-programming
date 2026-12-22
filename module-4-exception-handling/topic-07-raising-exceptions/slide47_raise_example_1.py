# Module 4, slide 47: A wallet that refuses bad payments
class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def pay(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be more than ₱0.")
        if amount > self.balance:
            raise ValueError("Not enough balance.")
        self.balance -= amount


wallet = Wallet("Ana", 300.00)
wallet.pay(120.00)
print(f"Balance: ₱{wallet.balance:.2f}")
wallet.pay(500.00)
