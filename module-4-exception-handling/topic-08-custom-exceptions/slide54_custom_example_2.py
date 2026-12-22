# Module 4, slide 54: Carry extra data in your error
class InsufficientBalanceError(Exception):
    def __init__(self, balance, amount):
        msg = f"Need ₱{amount:.2f}, have ₱{balance:.2f}"
        super().__init__(msg)
        self.short_by = amount - balance


def pay(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError(balance, amount)
    return balance - amount


try:
    pay(120.00, 500.00)
except InsufficientBalanceError as e:
    print("Payment failed:", e)
    print(f"Top up at least ₱{e.short_by:.2f}")
