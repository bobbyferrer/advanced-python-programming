# Module 4, slide 57: A custom __init__ without super(): strange message (wrong on purpose)
class InsufficientBalanceError(Exception):
    def __init__(self, balance, amount):
        self.short_by = amount - balance


try:
    raise InsufficientBalanceError(120.00, 500.00)
except InsufficientBalanceError as e:
    print("Payment failed:", e)
