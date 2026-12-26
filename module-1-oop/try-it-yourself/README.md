# Module 1: Try it yourself

Three small tasks from the end of the Module 1 slides. Write down the output you expect, write your code, then open the answer to compare. Each answer explains how the code works and why it is written that way.

## Task 1: Carinderia menu

Write a class `MenuItem` with `name` and `price`. Add `__str__` so `print` shows `Chicken Adobo - ₱85.00`. Make two items and print them.

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide86_answer_1.py](slide86_answer_1.py). Tasks 1 and 2 share one file.

```python
class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ₱{self.price:.2f}"

    def discounted_price(self):
        return self.price * 0.80  # 20% off


adobo = MenuItem("Chicken Adobo", 85.00)
sinigang = MenuItem("Sinigang na Baboy", 110.00)
print(adobo)
print(sinigang)
print(f"Senior price: ₱{sinigang.discounted_price():.2f}")
```

**Output**

```text
Chicken Adobo - ₱85.00
Sinigang na Baboy - ₱110.00
Senior price: ₱88.00
```

**How it works**

1. `__init__` saves `name` and `price` on the new object, like `Product` in Module 1.
2. `print(adobo)` calls `__str__` and prints the text it returns. `:.2f` always shows 2 decimals, so 85.0 becomes 85.00.

**Why it is written this way**

- The label is written once, inside the class. Every menu item prints in the same format, and to change the format you edit one line.
- `__str__` uses `return`, not `print()`. Python needs the text back so it can print it, or put it inside an f-string.

</details>

## Task 2: Senior discount

Add a method `discounted_price()` that returns the price with 20% off. Print it for Sinigang na Baboy (₱110.00).

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide86_answer_1.py](slide86_answer_1.py), inside the class:

```python
    def discounted_price(self):
        return self.price * 0.80  # 20% off
```

Output: `Senior price: ₱88.00`

**How it works**

1. `sinigang.discounted_price()` passes `sinigang` in as `self`, so the method uses that item's own price.
2. 20% off means the customer pays 80%: 110.00 × 0.80 = ₱88.00.

**Why it is written this way**

- The method **returns** a new number and does not change `self.price`. The regular price must stay ₱110.00 for the next customer.
- It returns a plain number, not the text "₱88.00". You can still add it to a total, and format it only when you print it.

</details>

## Task 3: References

Use the `Wallet` class from Topic 10. **Without running it**, predict the 4 values printed. Then run it to check.

```python
class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance


a = Wallet("Lito", 200.00)
b = a
b.balance = b.balance + 50
c = Wallet("Lito", 250.00)
print(a.balance, a is b, a is c, a == c)
```

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide87_answer_3.py](slide87_answer_3.py).

```python
class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance


a = Wallet("Lito", 200.00)
b = a
b.balance = b.balance + 50
c = Wallet("Lito", 250.00)
print(a.balance, a is b, a is c, a == c)
```

**Output**

```text
250.0 True False False
```

**How it works**

1. `b = a` does not copy the wallet. It gives the same wallet a second name.
2. Adding 50 through `b` changes that one wallet, so `a.balance` is 250.0.
3. `a is b` is `True`: one object, two names. `a is c` is `False`: `c` was built by its own call to `Wallet(...)`.
4. `a == c` is `False`, even though the owner and balance are the same.

**Why `a == c` is False**

- This `Wallet` has no `__eq__`. Python does not guess which attributes matter, so without `__eq__` it only checks if both are the same object, like `is`.
- To make them equal, you would write an `__eq__` that compares the owner and the balance.

</details>
