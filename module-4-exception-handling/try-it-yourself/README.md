# Module 4: Try it yourself

Three small tasks from the end of the Module 4 slides. Write down the output you expect, write your code, then open the answer to compare. Each answer explains how the code works and why it is written that way.

## Task 1: raise + as e

Write `parse_km(text)` for a jeepney app. It converts text with `float()` and raises `ValueError` if the km is negative. Test `"5"`, `"five"` and `"-2"` in a loop, and print each result or the error message.

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide64_answer_1.py](slide64_answer_1.py).

```python
def parse_km(text):
    km = float(text)
    if km < 0:
        raise ValueError("Distance cannot be negative.")
    return km


for text in ["5", "five", "-2"]:
    try:
        km = parse_km(text)
        print(f"{text}: {km} km")
    except ValueError as e:
        print(f"{text}: {e}")
```

**Output**

```text
5: 5.0 km
five: could not convert string to float: 'five'
-2: Distance cannot be negative.
```

**How it works**

1. `"5"` converts to 5.0 and passes the check.
2. `float("five")` raises Python's own `ValueError`, so the lines after it in `parse_km()` never run.
3. `"-2"` converts, but the `if` raises a `ValueError` with your own message.
4. `except ValueError as e` catches both, and `e` holds the message of whichever one happened.

**Why it is written this way**

- A negative distance is a bad **value**, so `ValueError` is the right type. Because Python's error has the same type, one `except` is enough.
- The `try` is inside the loop. If it were around the loop, the first bad text would end the loop and `"-2"` would never be tested.
- `parse_km()` raises and does not print. A website and a terminal program can both use it and show the error in their own way.

</details>

## Task 2: multiple except + else/finally

Carinderia `order(item, qty_text)` with a menu of adobo ₱90 and sinigang ₱110. Catch `KeyError` and `ValueError` with different messages. `else` prints the total; `finally` prints `Next customer!`

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide65_answer_2.py](slide65_answer_2.py).

```python
menu = {"adobo": 90.00, "sinigang": 110.00}


def order(item, qty_text):
    try:
        total = menu[item] * int(qty_text)
    except KeyError:
        print(f"Sorry, no {item} today.")
    except ValueError:
        print("Quantity must be a whole number.")
    else:
        print(f"{qty_text} {item}: ₱{total:.2f}")
    finally:
        print("Next customer!")


order("adobo", "2")
order("lechon", "1")
order("sinigang", "one")
```

**Output**

```text
2 adobo: ₱180.00
Next customer!
Sorry, no lechon today.
Next customer!
Quantity must be a whole number.
Next customer!
```

**How it works**

1. `order("adobo", "2")` works: `try` finishes, then `else` prints 90 × 2 = ₱180.00.
2. `order("lechon", "1")`: `menu["lechon"]` raises `KeyError`, because it is not in the dictionary.
3. `order("sinigang", "one")`: the dish exists, but `int("one")` raises `ValueError`.
4. `finally` prints `Next customer!` all three times.

**Why it is written this way**

- Two separate `except` blocks give two useful messages. "Something went wrong" would not tell the customer what to fix.
- Only the risky line is in `try`. The total is printed in `else`, which runs only when there was no error.
- `finally` saves you from writing `Next customer!` in three places.

</details>

## Task 3: custom exception

Barangay announcement board: make `BlockedWordError`. A helper `check_post(text)` raises it for "scam" or "casino" (any case). The caller prints `Posted:` or `Rejected:` for two posts.

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide66_answer_3.py](slide66_answer_3.py).

```python
class BlockedWordError(Exception):
    pass


BLOCKED = ["scam", "casino"]


def check_post(text):
    for word in BLOCKED:
        if word in text.lower():
            raise BlockedWordError(f"Blocked word: {word}")


posts = ["Clean-up drive on Saturday!", "Win big at the CASINO!"]

for post in posts:
    try:
        check_post(post)
    except BlockedWordError as e:
        print("Rejected:", e)
    else:
        print("Posted:", post)
```

**Output**

```text
Posted: Clean-up drive on Saturday!
Rejected: Blocked word: casino
```

**How it works**

1. `class BlockedWordError(Exception): pass` is a complete exception. It gets everything it needs from `Exception`.
2. `text.lower()` makes a lowercase copy, so "CASINO" matches "casino".
3. At the first blocked word, `raise` stops the helper and sends the message to the caller.
4. If nothing was raised, `else` prints the post.

**Why it is written this way**

- The helper finds the problem and the caller decides what to do about it. The same helper could be used where the caller deletes the post or sends a warning.
- Your own error type means `except BlockedWordError` catches only this problem. A bug that raises `TypeError` would still show.
- PesoWallet uses the same pattern in Module 6: `wallet.pay()` raises, and the view catches.

</details>
