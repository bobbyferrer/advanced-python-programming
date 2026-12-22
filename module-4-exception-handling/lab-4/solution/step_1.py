class WalletError(Exception):
    """Parent of every e-wallet error."""


class InvalidAmountError(WalletError):
    """The amount is 0 or less."""


class InsufficientBalanceError(WalletError):
    """The amount is bigger than the balance."""

    def __init__(self, balance, amount):
        super().__init__(f"Need ₱{amount:,.2f}, have ₱{balance:,.2f}.")
        self.short_by = amount - balance


print(issubclass(InvalidAmountError, WalletError))
print(issubclass(InsufficientBalanceError, Exception))
error = InsufficientBalanceError(750.00, 5000.00)
print(error)
print(error.short_by)
