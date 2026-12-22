# Lab 4 answers, explained

This page has the answer to every step of [Lab 4](../README.md), how it works, and why it is written that way. Try the lab first.

If your output matches, your answer is right, even if your code looks a little different.

## Step 1: A family of wallet errors

Full file: [step_1.py](step_1.py)

```python
class WalletError(Exception):
    """Parent of every e-wallet error."""


class InvalidAmountError(WalletError):
    """The amount is 0 or less."""


class InsufficientBalanceError(WalletError):
    """The amount is bigger than the balance."""

    def __init__(self, balance, amount):
        super().__init__(f"Need ₱{amount:,.2f}, have ₱{balance:,.2f}.")
        self.short_by = amount - balance
```

**Output**

```text
True
True
Need ₱5,000.00, have ₱750.00.
4250.0
```

**How it works**

1. `class WalletError(Exception):` makes a new kind of error. Inheriting from `Exception` is what lets you `raise` it.
2. The two children inherit from `WalletError`, so both are also a kind of `WalletError`.
3. `InsufficientBalanceError` takes the two numbers, builds the message and passes it to `super().__init__(...)`. That is the text you see when you print the error.
4. It also saves `short_by`: 5000 − 750 = 4250.0.

**Why it is written this way**

- Your own error types say **what** went wrong. `except InsufficientBalanceError` is much clearer than catching `ValueError` and reading its message.
- The shared parent gives you a choice: catch one exact problem, or catch every wallet problem with `except WalletError`.
- `short_by` is saved as a number, so other code can use it. Without it, you would have to dig the number out of the message text.
- Without `super().__init__(message)`, printing the error shows `(750.0, 5000.0)` instead of a sentence.

## Step 2: pay() raises the right error

Full file: [step_2.py](step_2.py)

```python
    def pay(self, amount):
        if amount <= 0:
            raise InvalidAmountError(f"Amount must be more than ₱0, not {amount}.")
        if amount > self.balance:
            raise InsufficientBalanceError(self.balance, amount)
        self.balance = self.balance - amount
```

**Output**

```text
Balance: ₱750.00
```

**How it works**

1. The method checks the amount, then the balance, and only then subtracts.
2. `raise` stops the method right there. If either check fails, the last line never runs.

**Why it is written this way**

- **Check first, change last.** If you subtracted first and checked after, a payment that failed would still have taken the money.
- `pay()` raises an error instead of printing a message. The class does not know if it is used in a terminal, a website or a test. It reports the problem, and the code that called it decides what to show.

## Step 3: A loop with try / except ValueError

Full file: [step_3.py](step_3.py)

```python
for text in inputs:
    print(f'Paying "{text}"...')
    try:
        amount = float(text)
        wallet.pay(amount)
    except ValueError:
        print(f"  ✗ '{text}' is not a number. Type digits, like 250.")
```

**Output**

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

The crash is the **expected** result of this step.

**How it works**

1. `float("250")` works, `pay()` works, and nothing is printed because there is no success message yet.
2. `float("five")` raises `ValueError`. Python jumps to the `except` block, skips `pay()`, and the loop goes on.
3. For `"-50"`, `float()` works but `pay()` raises `InvalidAmountError`. That is not a `ValueError`, so no `except` matches and the program stops.

**Why this step is here**

- `except` catches only the types you name. This crash shows that an error you did not plan for is still visible, which is good.
- `except:` with no type would hide the crash, but it would also hide real bugs, such as a misspelled variable name.

## Step 4: All the except blocks, else and finally

Full file: [step_4.py](step_4.py)

```python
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
```

**Output**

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

**How it works**

| Input | What happens | Blocks that run |
|---|---|---|
| `"250"` | Everything works | `try`, `else`, `finally` |
| `"five"` | `float()` raises `ValueError` | `try`, `except ValueError`, `finally` |
| `"-50"` | `pay()` raises `InvalidAmountError` | `try`, `except WalletError`, `finally` |
| `"5000"` | `pay()` raises `InsufficientBalanceError` | `try`, `except InsufficientBalanceError`, `finally` |

`as e` gives the error object a name. `{e}` prints its message, and `e.short_by` reads the extra number from Step 1.

**Why it is written this way**

- **The order of the except blocks matters.** Python uses the first one that matches. `InsufficientBalanceError` is a `WalletError`, so if `except WalletError` came first, it would catch both, and the "top up" message would never show.
- `except WalletError` also catches `InvalidAmountError`, because a parent type catches all of its children.
- The success message is in `else`, so it only shows after a clean payment. It also keeps `try` short: only the lines that can fail.
- `finally` runs after success and after every error, so the attempt is always logged. If you put that print in `try`, the failed payments would not be logged.

## Challenge: top_up() with a limit

Full file: [wallet_challenge.py](wallet_challenge.py)

```python
class LimitExceededError(WalletError):
    """The balance would go over the wallet limit."""
```

```python
    def top_up(self, amount):
        if amount <= 0:
            raise InvalidAmountError(f"Amount must be more than ₱0, not {amount}.")
        if self.balance + amount > Wallet.LIMIT:
            raise LimitExceededError(f"Limit is ₱{Wallet.LIMIT:,.2f}.")
        self.balance = self.balance + amount
```

**Output**

```text
Top up "500"...
  ✓ Balance: ₱1,500.00
Top up "0"...
  ✗ InvalidAmountError: Amount must be more than ₱0, not 0.0.
Top up "200000"...
  ✗ LimitExceededError: Limit is ₱100,000.00.
```

**How it works**

1. `"500"` passes both checks: the balance becomes ₱1,500.00.
2. `"0"` raises `InvalidAmountError`. `"200000"` would bring the balance over ₱100,000.00, so it raises `LimitExceededError`.
3. One `except WalletError as e` catches both. `type(e).__name__` shows which one it was.

**Why it is written this way**

- Adding a new error type did not need a new `except` block, because it joined the same family.
- The check uses `self.balance + amount`, the balance **after** the top-up. Checking only `amount > LIMIT` would let many small top-ups pass the limit.
- `LIMIT` is a class attribute, so every wallet follows the same rule. `100_000.00` is the same number as `100000.00`; the underscore only makes it easier to read.

## Think about it: answers

**1. Why does `"-50"` get caught by `except WalletError` even though pay() raised InvalidAmountError?**

InvalidAmountError is a **child** of WalletError. `except Parent` catches the parent and all of its children.

**2. Why put the success message in `else` instead of right after `wallet.pay(amount)` inside try?**

Code in `try` should be only the lines that can fail. If the success print were inside try and it failed for another reason, an except block might hide that bug. `else` makes it clear: this runs only after a clean payment.

**3. Which line in your program would you change to write the attempt to a log file instead of printing it?**

The print in `finally`, because finally runs after every attempt, success or error. You will do exactly this in PesoWallet's `send_money()` view (Module 6) with `logger.info(...)`.
