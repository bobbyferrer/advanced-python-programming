class WalletError(Exception):
    """Parent of every e-wallet error."""


class InvalidAmountError(WalletError):
    """The amount is 0 or less."""


class InsufficientBalanceError(WalletError):
    """The amount is bigger than the balance."""

    def __init__(self, balance, amount):
        super().__init__(f"Need ₱{amount:,.2f}, have ₱{balance:,.2f}.")
        self.short_by = amount - balance


class LimitExceededError(WalletError):
    """The balance would go over the wallet limit."""


class Wallet:
    LIMIT = 100_000.00          # sample limit only

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def pay(self, amount):
        if amount <= 0:
            raise InvalidAmountError(f"Amount must be more than ₱0, not {amount}.")
        if amount > self.balance:
            raise InsufficientBalanceError(self.balance, amount)
        self.balance = self.balance - amount

    def top_up(self, amount):
        if amount <= 0:
            raise InvalidAmountError(f"Amount must be more than ₱0, not {amount}.")
        if self.balance + amount > Wallet.LIMIT:
            raise LimitExceededError(f"Limit is ₱{Wallet.LIMIT:,.2f}.")
        self.balance = self.balance + amount


wallet = Wallet("Ana", 1000.00)

for text in ["500", "0", "200000"]:
    print(f'Top up "{text}"...')
    try:
        wallet.top_up(float(text))
    except ValueError:
        print("  ✗ Not a number.")
    except WalletError as e:
        print(f"  ✗ {type(e).__name__}: {e}")
    else:
        print(f"  ✓ Balance: ₱{wallet.balance:,.2f}")
