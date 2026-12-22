# Module 3: Try it yourself

Three small tasks from the end of the Module 3 slides. Write down the output you expect, write your code, then open the answer to compare. Each answer explains how the code works and why it is written that way.

## Task 1: inheritance + super()

Write `MenuItem` with `name`, `price` and a `__str__` like `Pork Sisig - ₱120.00`. Make a child `ComboMeal` that adds a `drink` and shows `Sisig Combo - ₱150.00 + Iced Tea`. Use `super()` twice.

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide60_answer_1.py](slide60_answer_1.py).

```python
class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ₱{self.price:.2f}"


class ComboMeal(MenuItem):
    def __init__(self, name, price, drink):
        super().__init__(name, price)
        self.drink = drink

    def __str__(self):
        return f"{super().__str__()} + {self.drink}"


print(MenuItem("Pork Sisig", 120))
print(ComboMeal("Sisig Combo", 150, "Iced Tea"))
```

**Output**

```text
Pork Sisig - ₱120.00
Sisig Combo - ₱150.00 + Iced Tea
```

**How it works**

1. `class ComboMeal(MenuItem):` makes ComboMeal a kind of MenuItem.
2. `super().__init__(name, price)` lets the parent save the name and price. The child then saves `drink`.
3. `super().__str__()` returns `Sisig Combo - ₱150.00`, and the child adds ` + Iced Tea`.

**Why it is written this way**

- A child's `__init__` **replaces** the parent's. Without the `super()` call, `name` and `price` would never be saved, and printing would raise `AttributeError`.
- The price format is written once, in the parent. If you change it there, combos change too.
- You don't pass `self` to `super().__init__()`. Python already does that for you.

</details>

## Task 2: overriding + polymorphism

Write `BarangayDocument` with `fee()` returning 50.00. Children: `Indigency` (free) and `BusinessClearance` (₱500.00). Loop over one of each, print each fee, then the total.

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide61_answer_2.py](slide61_answer_2.py).

```python
class BarangayDocument:
    def fee(self):
        return 50.00


class Indigency(BarangayDocument):
    def fee(self):
        return 0.00


class BusinessClearance(BarangayDocument):
    def fee(self):
        return 500.00


docs = [BarangayDocument(), Indigency(), BusinessClearance()]
for d in docs:
    print(f"{type(d).__name__}: ₱{d.fee():.2f}")
print(f"Total: ₱{sum(d.fee() for d in docs):.2f}")
```

**Output**

```text
BarangayDocument: ₱50.00
Indigency: ₱0.00
BusinessClearance: ₱500.00
Total: ₱550.00
```

**How it works**

1. Each child has its own `fee()`, which replaces the parent's.
2. `d.fee()` runs the version that belongs to that object's class.
3. `type(d).__name__` gives the class name to print.
4. `sum(...)` calls `fee()` on each document again: 50 + 0 + 500 = ₱550.00.

**Why it is written this way**

- There is no `if` that checks the document type. Each class knows its own fee, so a new document type needs one new class, and the loop stays the same.
- The parent returns 50.00, the normal fee. A child that says nothing about its fee simply costs ₱50.00. In Lab 3, `Ride` raises `NotImplementedError` instead, because a ride has no sensible normal fare.

</details>

## Task 3: visibility

Write `Wallet` with a public `owner` and a private `__pin`. Add `check_pin(pin)`. Test PIN `"2580"` with the right and wrong PIN, then print `vars()` of the wallet.

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide62_answer_3.py](slide62_answer_3.py).

```python
class Wallet:
    def __init__(self, owner, pin):
        self.owner = owner
        self.__pin = pin

    def check_pin(self, pin):
        return pin == self.__pin


maya = Wallet("Ben", "2580")
print(maya.check_pin("2580"))
print(maya.check_pin("0000"))
print(vars(maya))
```

**Output**

```text
True
False
{'owner': 'Ben', '_Wallet__pin': '2580'}
```

**How it works**

1. Inside the class, Python changes `self.__pin` to `self._Wallet__pin` everywhere, so `check_pin()` still finds it.
2. `return pin == self.__pin` gives back `True` or `False` directly. No `if` is needed.
3. `vars()` shows the attributes as Python really stores them, with the new name.

**Why it is written this way**

- `check_pin()` answers yes or no and never gives the PIN away. Outside code can test a PIN without reading it.
- The PIN is text, not a number, because a PIN can start with 0. As a number, `0258` would lose its zero.
- `vars()` also proves that the PIN is still there to read. Two underscores prevent accidents; they do not lock or encrypt anything.

</details>
