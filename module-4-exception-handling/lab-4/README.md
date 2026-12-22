# Lab 4: Build an e-wallet that handles every bad payment

**Goal:** Create a family of custom exceptions, raise them from a Wallet class, and catch each one with try / except / else / finally so the program never crashes.

| Module | Time | You need |
|---|---|---|
| 4 · Exception Handling | about 35 minutes | Python 3.12 or 3.13, any code editor, a terminal |

**You will use:** custom exceptions, `raise`, try / except, multiple except, `as e`, `else`, `finally`, exception attributes

## Setup

*3 min*

Make a **module4** folder with a new file **wallet.py**.

**Windows · PowerShell or Command Prompt**

```bash
mkdir C:\module4
cd C:\module4
python wallet.py
```

**macOS / Linux · Terminal**

```bash
mkdir ~/module4
cd ~/module4
python3 wallet.py
```

Ana's e-wallet starts with **₱1,000.00**. She will try four payments, typed as text, the way a real app receives them:

| Input | What should happen |
|---|---|
| `"250"` | Paid. Balance goes down to ₱750.00 |
| `"five"` | Not a number (a word, not digits). float() raises ValueError |
| `"-50"` | A number, but 0 or less. pay() raises InvalidAmountError |
| `"5000"` | More than the balance. pay() raises InsufficientBalanceError, and we show how much to top up |

## Starter code

The same code is in [`wallet.py`](wallet.py), ready to copy or download.

**wallet.py · starter**

```python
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
```

## Steps

### Step 1: A family of wallet errors

Create a parent `WalletError(Exception)` and two children. A one-line docstring is enough as the class body. `InsufficientBalanceError` needs its own `__init__(self, balance, amount)`: it builds a message, passes it to `super().__init__(message)`, and saves `self.short_by = amount - balance`.

**Pattern**

```python
class WalletError(Exception):
    """Parent of every e-wallet error."""


class InsufficientBalanceError(WalletError):
    def __init__(self, balance, amount):
        super().__init__(f"Need ₱{amount:,.2f}, have ₱{balance:,.2f}.")
        self.short_by = ...
```

Temporary test code (put it under the classes, delete it after this step):

**Test code**

```python
print(issubclass(InvalidAmountError, WalletError))
print(issubclass(InsufficientBalanceError, Exception))
error = InsufficientBalanceError(750.00, 5000.00)
print(error)
print(error.short_by)
```

**▶ Expected output**

```text
True
True
Need ₱5,000.00, have ₱750.00.
4250.0
```

### Step 2: Wallet.pay() raises the right error

In `pay(amount)`, check before you change the balance: raise `InvalidAmountError` when the amount is 0 or less, and `InsufficientBalanceError(self.balance, amount)` when it is bigger than the balance. Only then subtract.

**Pattern for the first check**

```python
        if amount <= 0:
            raise InvalidAmountError(f"Amount must be more than ₱0, not {amount}.")
```

Quick test (replace it in Step 3):

**Test code**

```python
wallet = Wallet("Ana", 1000.00)
wallet.pay(250.00)
print(f"Balance: ₱{wallet.balance:,.2f}")
```

**▶ Expected output**

```text
Balance: ₱750.00
```

### Step 3: Loop over the inputs with try / except ValueError

Use the starter's `wallet` and `inputs`. For each text: print `Paying "…"...`, then inside `try:` convert with `float(text)` and call `wallet.pay(amount)`. Catch only `ValueError` for now.

**Test code**

```python
wallet = Wallet("Ana", 1000.00)
inputs = ["250", "five", "-50", "5000"]

for text in inputs:
    print(f'Paying "{text}"...')
    try:
        amount = float(text)
        wallet.pay(amount)
    except ValueError:
        print(f"  ✗ '{text}' is not a number. Type digits, like 250.")
```

**▶ Expected output**

```text
Paying "250"...
Paying "five"...
  ✗ 'five' is not a number. Type digits, like 250.
Paying "-50"...
Traceback (most recent call last):
  File "C:\module4\wallet.py", line 37, in <module>
    wallet.pay(amount)
  File "C:\module4\wallet.py", line 24, in pay
    raise InvalidAmountError(f"Amount must be more than ₱0, not {amount}.")
InvalidAmountError: Amount must be more than ₱0, not -50.0.
```

> [!WARNING]
> This crash is expected. `"five"` was handled, but nobody catches `InvalidAmountError`, so the program stops at `"-50"` and never tries `"5000"`. Step 4 fixes that. Your line numbers may differ. Also notice: `"250"` printed nothing, because there is no success message yet.

### Step 4: Add the other except blocks, else and finally

- `except InsufficientBalanceError as e:` print the message **and** `e.short_by`.
- `except WalletError as e:` catches every other wallet error, including InvalidAmountError.
- `else:` runs only when no error happened: print the success line with the new balance.
- `finally:` runs every time: print `  Attempt logged.`

> [!NOTE]
> Order matters. Python uses the **first** except that matches. Put `InsufficientBalanceError` **before** `WalletError`, or the parent catches it first and short_by never shows.

**▶ Expected output (full run)**

```text
Paying "250"...
  ✓ Paid ₱250.00. Balance: ₱750.00
  Attempt logged.
Paying "five"...
  ✗ 'five' is not a number. Type digits, like 250.
  Attempt logged.
Paying "-50"...
  ✗ Payment refused: Amount must be more than ₱0, not -50.0.
  Attempt logged.
Paying "5000"...
  ✗ Need ₱5,000.00, have ₱750.00. Top up at least ₱4,250.00.
  Attempt logged.
```

**✓ Done when**

- [ ] The program never crashes for the 4 inputs
- [ ] Each input prints a different message
- [ ] `"5000"` shows how much to top up
- [ ] “Attempt logged.” prints 4 times
- [ ] No bare `except:` anywhere

## Challenge (optional)

*10 min*

Add `top_up(amount)` to Wallet. It raises `InvalidAmountError` for 0 or less, and a new `LimitExceededError(WalletError)` when the balance would go over a class attribute `LIMIT = 100_000.00` (a sample limit). Test the inputs `"500"`, `"0"` and `"200000"` with **one** `except WalletError as e` block that prints `type(e).__name__` and the message.

## Think about it

**1.** Why does `"-50"` get caught by `except WalletError` even though pay() raised InvalidAmountError?

**2.** Why put the success message in `else` instead of right after `wallet.pay(amount)` inside try?

**3.** Which line in your program would you change to write the attempt to a log file instead of printing it?

## Check your answers

Try every step yourself first. Then open **[the answers, explained](solution)**. For each part you will see the code, how it works, and why it is written that way.

## Common errors in this lab

| Last line of the error (or what you see) | Usual cause | Fix |
|---|---|---|
| Traceback, even with an except block | The except names a different type than the one raised | Copy the type from the last line of the traceback |
| The short_by message never shows | `except WalletError` is above `except InsufficientBalanceError` | Put the specific (child) except blocks first |
| `print(e)` shows `(750.0, 5000.0)` | The custom `__init__` forgot `super().__init__(message)` | Pass the message to super().`__init__()` |
| `TypeError: InvalidAmountError() takes no arguments` | `class InvalidAmountError:` without a parent | `class InvalidAmountError(WalletError):` |
| `TypeError: '<=' not supported between instances of 'str' and 'int'` | `pay(text)` got the text, not the float | Convert first: `amount = float(text)` |
| `NameError: name 'e' is not defined` | `e` used after the except block ended | Use e only inside its except block |

> [!TIP]
> Still stuck? Use the **Error lookup** slide at the end of the Module 4 deck.
