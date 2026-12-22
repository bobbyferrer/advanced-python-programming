# Module 4, slide 55: Catch a whole family with the parent class
class WalletError(Exception):
    pass


class InsufficientBalanceError(WalletError):
    pass


class AccountLockedError(WalletError):
    pass


errors = [InsufficientBalanceError("Not enough balance."),
          AccountLockedError("Too many wrong PINs.")]

for error in errors:
    try:
        raise error
    except WalletError as e:
        print(f"Caught {type(e).__name__}: {e}")
