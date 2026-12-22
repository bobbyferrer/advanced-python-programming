# Module 1, slide 34: An attribute that only exists after a method runs (wrong on purpose)
class Wallet:
    def __init__(self, owner):
        self.owner = owner

    def pay(self, amount):
        self.last_payment = amount


w = Wallet("Ana")
print(w.last_payment)
