# Module 2: Try it yourself

Three small tasks from the end of the Module 2 slides. Write down the output you expect, write your code, then open the answer to compare. Each answer explains how the code works and why it is written that way.

## Task 1: @property

Write `MenuItem` with `name` and `price`. Add a property `senior_price` that returns the price with 20% off. Print it for Sinigang na Baboy (₱110.00), change the price to ₱120.00, and print it again.

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide63_answer_1.py](slide63_answer_1.py).

```python
class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @property
    def senior_price(self):
        return self.price * 0.80


sinigang = MenuItem("Sinigang na Baboy", 110.00)
print(f"₱{sinigang.senior_price:,.2f}")
sinigang.price = 120.00
print(f"₱{sinigang.senior_price:,.2f}")
```

**Output**

```text
₱88.00
₱96.00
```

**How it works**

1. `@property` lets you read `sinigang.senior_price` with no `()`.
2. The first time, it returns 110.00 × 0.80 = ₱88.00.
3. After the price changes, reading it again runs the method again: 120.00 × 0.80 = ₱96.00.

**Why it is written this way**

- If you saved `self.senior_price = price * 0.80` in `__init__`, it would stay at ₱88.00 after the price changed. A property is never out of date.
- It is a property and not a normal method because it describes the item, like its name or price. It needs no extra information.

</details>

## Task 2: class attribute + @classmethod

Write `ClearanceRequest` for barangay clearances with `name` and `purpose`. Add a shared `FEE = 50.00`, a `count` of requests, and `from_text()` that reads `"Juan Dela Cruz, Employment"`.

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide64_answer_2.py](slide64_answer_2.py).

```python
class ClearanceRequest:
    FEE = 50.00          # same fee for everyone
    count = 0

    def __init__(self, name, purpose):
        self.name = name
        self.purpose = purpose
        ClearanceRequest.count = ClearanceRequest.count + 1

    @classmethod
    def from_text(cls, text):
        name, purpose = text.split(",")
        return cls(name.strip(), purpose.strip())


req = ClearanceRequest.from_text("Juan Dela Cruz, Employment")
print(req.name, "|", req.purpose, "|", req.FEE)
print(ClearanceRequest.count, "request(s)")
```

**Output**

```text
Juan Dela Cruz | Employment | 50.0
1 request(s)
```

**How it works**

1. `FEE` and `count` are in the class body, so all requests share them.
2. `from_text()` gets the class as `cls`, splits the text at the comma, and `strip()` removes the space before "Employment".
3. `cls(...)` runs `__init__`, which saves the two values and adds 1 to the count.
4. `req.FEE` finds no `FEE` on the object, so Python reads the one on the class: 50.0.

**Why it is written this way**

- The counter is changed through the class name: `ClearanceRequest.count = ...`. With `self.count = ...`, each request would get its own number and the shared one would stay at 0.
- The counting is in `__init__`, because every way of making a request passes through it. `from_text()` does not need its own counting line.
- `from_text()` is a class method because it runs before any request exists.

</details>

## Task 3: setter

Give `MenuItem.price` a setter that raises `ValueError("Price must be more than zero")` for 0 or less. Make Chicken Adobo at ₱85.00, print the price, then try setting it to 0.

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide65_answer_3.py](slide65_answer_3.py). The error at the end is the goal: the setter refused the bad price.

```python
class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price          # uses the setter

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Price must be more than zero")
        self._price = value


adobo = MenuItem("Chicken Adobo", 85.00)
print(adobo.price)
adobo.price = 0
```

**Output**

```text
85.0
Traceback (most recent call last):
  File "slide65_answer_3.py", line 20, in <module>
    adobo.price = 0
    ^^^^^^^^^^^
  File "slide65_answer_3.py", line 14, in price
    raise ValueError("Price must be more than zero")
ValueError: Price must be more than zero
```

**How it works**

1. `self.price = price` in `__init__` already uses the setter. 85.00 passes the check and is saved in `self._price`.
2. `adobo.price` runs the getter, which returns `self._price`.
3. `adobo.price = 0` runs the setter again. `0 <= 0` is true, so `raise` stops it before the value is saved.

**Why it is written this way**

- The value is stored in `_price`. If the setter wrote to `self.price`, it would call itself until `RecursionError`.
- One check guards both the first price and every later change.
- The check uses `<=`, because the task says 0 is also not allowed. With `<`, a free adobo would pass.

</details>
