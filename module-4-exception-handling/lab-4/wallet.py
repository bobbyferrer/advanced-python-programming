# Lab 4 - E-wallet that handles every bad payment


# TODO (Step 1): class WalletError(Exception)
# TODO (Step 1): class InvalidAmountError(WalletError)
# TODO (Step 1): class InsufficientBalanceError(WalletError)
#                __init__(self, balance, amount) builds the message
#                and saves self.short_by = amount - balance


class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def pay(self, amount):
        # TODO (Step 2): raise InvalidAmountError if amount <= 0
        # TODO (Step 2): raise InsufficientBalanceError if amount > balance
        self.balance = self.balance - amount


# ---------- Test code: write it below this line ----------
wallet = Wallet("Ana", 1000.00)
inputs = ["250", "five", "-50", "5000"]

# TODO (Step 3): loop over inputs; in try: float() then pay()
# TODO (Step 4): except ValueError / InsufficientBalanceError as e /
#                WalletError as e, then else and finally
