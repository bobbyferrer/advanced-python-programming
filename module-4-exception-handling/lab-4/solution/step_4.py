class WalletError(Exception):
    """Parent of every e-wallet error."""


class InvalidAmountError(WalletError):
    """The amount is 0 or less."""


class InsufficientBalanceError(WalletError):
    """The amount is bigger than the balance."""

    def __init__(self, balance, amount):
        super().__init__(f"Need ₱{amount:,.2f}, have ₱{balance:,.2f}.")
        self.short_by = amount - balance


class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def pay(self, amount):
        if amount <= 0:
            raise InvalidAmountError(f"Amount must be more than ₱0, not {amount}.")
        if amount > self.balance:
            raise InsufficientBalanceError(self.balance, amount)
        self.balance = self.balance - amount


wallet = Wallet("Ana", 1000.00)
inputs = ["250", "five", "-50", "5000"]

for text in inputs:
    print(f'Paying "{text}"...')
    try:
        amount = float(text)
        wallet.pay(amount)
    except ValueError:
        print(f"  ✗ '{text}' is not a number. Type digits, like 250.")
    except InsufficientBalanceError as e:
        print(f"  ✗ {e} Top up at least ₱{e.short_by:,.2f}.")
    except WalletError as e:
        print(f"  ✗ Payment refused: {e}")
    else:
        print(f"  ✓ Paid ₱{amount:,.2f}. Balance: ₱{wallet.balance:,.2f}")
    finally:
        print("  Attempt logged.")
