# Lab 3 answers, explained

This page has the answer to every step of [Lab 3](../README.md), how it works, and why it is written that way. Try the lab first.

If your output matches, your answer is right, even if your code looks a little different.

## Step 1: The parent class Ride

Full file: [step_1.py](step_1.py)

```python
class Ride:
    def __init__(self, route):
        self.route = route

    def fare(self, km):
        raise NotImplementedError("Child must define fare()")
```

**Output**

```text
Cubao - Quiapo
```

**How it works**

1. `Ride` holds what every ride has: a route, saved by `__init__`.
2. `fare()` has no formula. It raises `NotImplementedError` because "a ride" in general has no price. Only a jeepney, a tricycle or a bus does.

**Why it is written this way**

- `raise NotImplementedError(...)` gives a clear message if a child class forgets to write `fare()`.
- `return 0` or `pass` would be worse. The program would keep running and quietly show a free ride, and you might not notice the mistake for weeks.

## Step 2: Jeepney, Tricycle and Bus

Full file: [step_2.py](step_2.py)

```python
class Jeepney(Ride):
    def fare(self, km):
        return 13.00 + 1.80 * max(0, km - 4)


class Tricycle(Ride):
    def fare(self, km):
        return 30.00 + 10.00 * km


class Bus(Ride):
    def __init__(self, route, aircon=False):
        super().__init__(route)      # Ride saves the route
        self.aircon = aircon         # Bus adds its own attribute

    def fare(self, km):
        base = 18.00 if self.aircon else 15.00
        return base + 2.65 * max(0, km - 5)
```

**Output**

```text
Jeepney 10 km: ₱23.80
Bus 10 km: ₱31.25
Alabang - Lawton True
```

**How it works**

1. `class Jeepney(Ride):` means a Jeepney **is a** Ride. It gets `__init__` and `route` for free and only replaces `fare()`.
2. `max(0, km - 4)` is the number of extra km. For 10 km it is 6, so the fare is 13.00 + 1.80 × 6 = ₱23.80.
3. Bus has its own `__init__`, because it needs one more value. `super().__init__(route)` lets Ride save the route, then Bus saves `aircon`.
4. The aircon bus starts at ₱18.00: 18.00 + 2.65 × 5 = ₱31.25.

**Why it is written this way**

- Without `max(0, ...)`, a 2 km trip would have -2 extra km, and the fare would drop below the minimum of ₱13.00.
- When a child writes its own `__init__`, Python runs **only** the child's. If Bus forgets `super().__init__(route)`, the route is never saved, and you get `AttributeError: 'Bus' object has no attribute 'route'`.
- `aircon=False` is a default, so an ordinary bus is just `Bus("Alabang - Lawton")`.

## Step 3: `__str__` in Ride, extended in Bus

Full file: [step_3.py](step_3.py)

In `Ride`:

```python
    def __str__(self):
        return f"{type(self).__name__} [{self.route}]"
```

In `Bus`:

```python
    def __str__(self):
        text = super().__str__()     # reuse Ride's __str__
        if self.aircon:
            text = text + " (aircon)"
        return text
```

**Output**

```text
Jeepney [Cubao - Quiapo]
Tricycle [Palengke - Purok 5]
Bus [Alabang - Lawton]
Bus [Baclaran - Fairview] (aircon)
```

**How it works**

1. `type(self).__name__` is the class name of the real object. For a Tricycle it is `Tricycle`, even though the code is written in `Ride`.
2. `super().__str__()` runs Ride's version and gives back its text, like `Bus [Baclaran - Fairview]`.
3. Bus adds ` (aircon)` to that text only when `self.aircon` is `True`.

**Why it is written this way**

- One `__str__` in the parent serves every child. If you add a `Train` class tomorrow, it prints correctly with no extra code.
- Bus **extends** the parent's text instead of copying the f-string. If you change Ride's format later, Bus follows by itself. A copy would have to be fixed by hand.

## Step 4: One loop for every ride

Full file: [step_4.py](step_4.py)

```python
rides = [
    Jeepney("Cubao - Quiapo"),
    Tricycle("Palengke - Purok 5"),
    Bus("Alabang - Lawton"),
    Bus("Baclaran - Fairview", aircon=True),
]

print("Fares for 5 km:")
for ride in rides:
    print(f"  {ride}: ₱{ride.fare(5):.2f}")

bus = rides[3]
print(isinstance(bus, Bus), isinstance(bus, Ride))
print(isinstance(bus, Jeepney))

Ride("Test route").fare(5)    # Ride alone has no fare rule
```

**Output**

```text
Fares for 5 km:
  Jeepney [Cubao - Quiapo]: ₱14.80
  Tricycle [Palengke - Purok 5]: ₱80.00
  Bus [Alabang - Lawton]: ₱15.00
  Bus [Baclaran - Fairview] (aircon): ₱18.00
True True
False
Traceback (most recent call last):
  File "C:\module3\fares.py", line 53, in <module>
    Ride("Test route").fare(5)    # Ride alone has no fare rule
    ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\module3\fares.py", line 6, in fare
    raise NotImplementedError("Child must define fare()")
NotImplementedError: Child must define fare()
```

The error at the end is the **goal**: `Ride` on its own refuses to guess a fare. Comment out the last line when you have seen it.

**How it works**

1. The list holds different kinds of objects. The loop calls `ride.fare(5)` the same way on each one.
2. Python looks at the object's own class first and runs the `fare()` it finds there: Jeepney's, Tricycle's or Bus's.
3. `isinstance(bus, Ride)` is `True` because a Bus is a kind of Ride. `isinstance(bus, Jeepney)` is `False`: they share a parent, but one is not the other.

**Why it is written this way**

- This is **polymorphism**: one line of code, a different rule for each object. There is no `if type == "jeepney"` anywhere.
- To add a new kind of ride, you write one new class and put it in the list. The loop stays the same. With `if` statements, you would have to find and edit every place that works out a fare.

## Step 5: Member visibility with FareCard

Full file: [step_5.py](step_5.py)

```python
class FareCard:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance      # protected: for this class and its children
        self.__pin = "1234"          # private: Python renames it

    @property
    def balance(self):               # read-only from outside
        return self._balance

    def pay(self, ride, km):
        self._balance = self._balance - ride.fare(km)


print("--- Member visibility ---")
card = FareCard("Juan", 100.00)
card.pay(Jeepney("Cubao - Quiapo"), 6)
print(f"Balance: ₱{card.balance:,.2f}")
print(hasattr(card, "__pin"))
print(card._FareCard__pin)
```

**Output (last 4 lines)**

```text
--- Member visibility ---
Balance: ₱83.40
False
1234
```

**How it works**

1. `_balance` has one underscore. Python does not block it. It is a message to other programmers: "please don't touch this from outside".
2. `__pin` has two underscores. Python renames it to `_FareCard__pin`, so `hasattr(card, "__pin")` is `False`.
3. `balance` is a property with a getter but no setter. You can read `card.balance`, but `card.balance = 500` raises `AttributeError`.
4. The card paid for 6 km by jeepney: 13.00 + 1.80 × 2 = ₱16.60, so ₱100.00 becomes ₱83.40.

**Why it is written this way**

- The balance should only change through `pay()`. If any code could write `card.balance = 500`, you could not trust the number.
- The last line shows that `card._FareCard__pin` still works. Private in Python means "hard to reach by accident". It is **not** a security lock, so a real app never stores a PIN as plain text like this.
- `pay()` takes any `ride` and calls `ride.fare(km)`. It works for every kind of ride, because of the polymorphism from Step 4.

## Challenge: StudentJeepney

Full file: [fares_challenge.py](fares_challenge.py)

```python
class StudentJeepney(Jeepney):
    DISCOUNT = 0.20                  # 20% student discount

    def fare(self, km):
        regular = super().fare(km)   # Jeepney's fare rule
        return regular * (1 - StudentJeepney.DISCOUNT)
```

**Output**

```text
Jeepney [Cubao - Quiapo]: ₱23.80
StudentJeepney [Cubao - Quiapo]: ₱19.04
True
```

**How it works**

1. `StudentJeepney` inherits from `Jeepney`, which inherits from `Ride`. That is why `isinstance(..., Ride)` is `True`.
2. `super().fare(km)` runs Jeepney's formula and gives ₱23.80 for 10 km.
3. The child takes 20% off: 23.80 × 0.80 = ₱19.04.

**Why it is written this way**

- The jeepney formula is not repeated. When the base fare changes, you edit `Jeepney`, and the student fare is right immediately.
- `DISCOUNT = 0.20` is a class attribute with a clear name, so a reader knows what the number means.

## Think about it: answers

**1. Jeepney has no `__init__`. How does `Jeepney("Cubao - Quiapo")` still get a route?**

It **inherits** `__init__` from Ride. Python looks in Jeepney first, does not find it, then uses Ride's.

**2. Why is it better for Bus to call `super().__str__()` than to copy Ride's f-string?**

If you later change Ride's format, Bus follows automatically. Only the extra part, (aircon), lives in Bus. No copy to forget to update.

**3. Why does the loop in Step 4 not need any `if` statements to choose the fare rule?**

Each object already knows its own class. `ride.fare(5)` runs Jeepney's, Tricycle's or Bus's version depending on the object. That is polymorphism.
