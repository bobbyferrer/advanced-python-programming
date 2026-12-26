# Lab 3: Build a jeepney, tricycle and bus fare calculator

**Goal:** Write a parent class Ride and three child classes that each override fare(). Use super() to reuse the parent's code, and loop over different rides with one line of code.

| Module | Time | You need |
|---|---|---|
| 3 · Inheritance and Polymorphism | about 45 minutes | Python 3.12 or 3.13, any code editor, a terminal |

**You will use:** `inheritance`, `overriding`, `super().__init__()`, `super().__str__()`, `polymorphism`, `isinstance()`, `NotImplementedError`, `member visibility (_ and __)`

## Setup

*3 min*

Make a **module3** folder with a new file **fares.py**.

**Windows · PowerShell or Command Prompt**

```bash
mkdir C:\module3
cd C:\module3
python fares.py
```

**macOS / Linux · Terminal**

```bash
mkdir ~/module3
cd ~/module3
python3 fares.py
```

> [!NOTE]
> The fares in this lab are **sample numbers** for practice, not official LTFRB rates.

| Ride | Sample fare rule | 5 km costs |
|---|---|---|
| Jeepney | ₱13.00 for the first 4 km, + ₱1.80 for each km after | ₱14.80 |
| Tricycle | ₱30.00 + ₱10.00 per km | ₱80.00 |
| Bus (ordinary) | ₱15.00 for the first 5 km, + ₱2.65 for each km after | ₱15.00 |
| Bus (aircon) | ₱18.00 for the first 5 km, + ₱2.65 for each km after | ₱18.00 |

## Starter code

The same code is in [`fares.py`](fares.py), ready to copy or download.

**fares.py · starter**

```python
# Lab 3 - Jeepney, tricycle and bus fare calculator
# Sample fares only (not official LTFRB rates).


class Ride:
    # TODO (Step 1): __init__(self, route) saves the route
    # TODO (Step 1): fare(self, km) raises NotImplementedError
    # TODO (Step 3): __str__ returns "Jeepney [Cubao - Quiapo]"
    pass


# TODO (Step 2): class Jeepney(Ride)  -> ₱13.00 for the first 4 km,
#                                         + ₱1.80 per km after that
# TODO (Step 2): class Tricycle(Ride) -> ₱30.00 + ₱10.00 per km
# TODO (Step 2): class Bus(Ride)      -> adds aircon (default False);
#                ₱15.00 (aircon ₱18.00) for the first 5 km,
#                + ₱2.65 per km after that
# TODO (Step 3): Bus.__str__ adds " (aircon)" using super().__str__()


# ---------- Test code: write it below this line ----------
```

## Steps

### Step 1: The parent class Ride

`Ride` holds what every ride has in common: a `route`. It also has a `fare(km)` method, but a plain Ride has no fare rule, so it **raises** `NotImplementedError("Child must define fare()")`. That forces every child class to write its own. You will learn **raise** in Module 4. For now, type the line as shown.

Test code:

**Test code**

```python
ride = Ride("Cubao - Quiapo")
print(ride.route)
```

**▶ Expected output**

```text
Cubao - Quiapo
```

### Step 2: Jeepney, Tricycle and Bus: override fare(km)

Write each child as `class Jeepney(Ride):`. The child **inherits** `__init__` and `route` from Ride, so Jeepney and Tricycle only need their own `fare(km)`. Use `max(0, km - 4)` so a short trip never gives a negative number of extra km.

Bus is different: it adds an `aircon` attribute. Its `__init__` must call `super().__init__(route)` first, so Ride still saves the route.

**Pattern for Bus**

```python
class Bus(Ride):
    def __init__(self, route, aircon=False):
        super().__init__(route)      # let Ride do its part
        self.aircon = aircon         # then add Bus's own data

    def fare(self, km):
        base = 18.00 if self.aircon else 15.00
        return ...
```

**Replace** the Step 1 test code with:

**Test code**

```python
jeep = Jeepney("Cubao - Quiapo")
bus = Bus("Alabang - Lawton", aircon=True)
print(f"Jeepney 10 km: ₱{jeep.fare(10):.2f}")
print(f"Bus 10 km: ₱{bus.fare(10):.2f}")
print(bus.route, bus.aircon)
```

**▶ Expected output**

```text
Jeepney 10 km: ₱23.80
Bus 10 km: ₱31.25
Alabang - Lawton True
```

> [!TIP]
> Check the math yourself: jeepney 13.00 + 1.80 × 6 = 23.80. Aircon bus 18.00 + 2.65 × 5 = 31.25.

### Step 3: `__str__` in Ride, extended in Bus with super()

In Ride, add `__str__` that returns the class name and route, like `Jeepney [Cubao - Quiapo]`. Use `type(self).__name__` for the class name, so it works for every child without changes.

In Bus, **extend** it instead of rewriting it: get the parent's text with `super().__str__()` and add `" (aircon)"` when `self.aircon` is True.

**Replace** the test code with:

**Test code**

```python
jeep = Jeepney("Cubao - Quiapo")
trike = Tricycle("Palengke - Purok 5")
bus = Bus("Alabang - Lawton")
p2p = Bus("Baclaran - Fairview", aircon=True)
print(jeep)
print(trike)
print(bus)
print(p2p)
```

**▶ Expected output**

```text
Jeepney [Cubao - Quiapo]
Tricycle [Palengke - Purok 5]
Bus [Alabang - Lawton]
Bus [Baclaran - Fairview] (aircon)
```

### Step 4: One loop for every ride (polymorphism), then test the parent

**Polymorphism** means one line of code, `ride.fare(5)`, does the right thing for each kind of ride. **Replace** the test code with:

**Test code**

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

**▶ Expected output**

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

> [!WARNING]
> The traceback is the **goal**: Ride on its own refuses to guess a fare. Your line numbers may differ. Comment out the last line after you see it. (The lab slide writes this as `Ride().fare(5)` for short. Our Ride needs a route, so pass one: `Ride("Test route").fare(5)`.)

### Step 5: Member visibility: a FareCard with _balance and __pin

Python has no private keyword. It uses names instead: `_balance` (one underscore) means **protected**: “for this class and its children, please don't touch from outside”. `__pin` (two underscores) is **private**: Python renames it to `_FareCard__pin` so it can't be reached by accident. A `@property` with no setter lets outside code **read** the balance but not change it.

Comment out the Step 4 test line, then **add** this at the bottom:

**Code · add at the bottom**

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

**▶ Expected output (last 4 lines)**

```text
--- Member visibility ---
Balance: ₱83.40
False
1234
```

Now try these two lines one at a time, then delete them:

**Try it**

```python
print(card.__pin)
card.balance = 500
```

**✗ What you will see (one per line you try)**

```text
AttributeError: 'FareCard' object has no attribute '__pin'
AttributeError: property 'balance' of 'FareCard' object has no setter
```

> [!NOTE]
> The card paid a Jeepney fare for 6 km: ₱13.00 + ₱1.80 × 2 = ₱16.60, so ₱100.00 becomes ₱83.40. `pay()` works with any ride: that's polymorphism again.

**✓ Done when**

- [ ] The file runs with no errors (with the last test line commented out)
- [ ] Each ride prints a different fare for the same km
- [ ] Bus uses `super().__init__()` and `super().__str__()`
- [ ] `isinstance(bus, Ride)` prints True
- [ ] `Ride("Test route").fare(5)` raises NotImplementedError
- [ ] `card.balance` reads ₱83.40, but `card.__pin` and `card.balance = 500` raise AttributeError

## Challenge (optional)

*10 min*

Students get 20% off. Write `StudentJeepney(Jeepney)` with a class attribute `DISCOUNT = 0.20`. Its `fare(km)` must **not** repeat the jeepney formula: get the regular fare with `super().fare(km)` and take 20% off. Print a Jeepney and a StudentJeepney fare for 10 km (expected ₱23.80 and ₱19.04), and check `isinstance(StudentJeepney("UP - Katipunan"), Ride)`.

## Think about it

**1.** Jeepney has no `__init__`. How does `Jeepney("Cubao - Quiapo")` still get a route?

**2.** Why is it better for Bus to call `super().__str__()` than to copy Ride's f-string?

**3.** Why does the loop in Step 4 not need any `if` statements to choose the fare rule?

## Check your answers

Try every step yourself first. Then open **[the answers, explained](solution)**. For each part you will see the code, how it works, and why it is written that way.

## Common errors in this lab

| Last line of the error | Usual cause | Fix |
|---|---|---|
| `AttributeError: 'Bus' object has no attribute 'route'` | Bus's `__init__` forgot `super().__init__(route)` | Call super().`__init__`(route) as the first line |
| `TypeError: Ride.__init__() takes 2 positional arguments but 3 were given` | `super().__init__(self, route)`: self passed twice | Leave out self: `super().__init__(route)` |
| `NotImplementedError: Child must define fare()` for Tricycle | A typo, like `def fares(...)`, so the parent's fare() runs | Match the method name exactly: fare |
| `TypeError: Jeepney() takes no arguments` | `class Jeepney:` without `(Ride)`, so there is no `__init__` | `class Jeepney(Ride):` |
| `NameError: name 'Ride' is not defined` | A child class is written above Ride | Move Ride to the top |

> [!TIP]
> Still stuck? Use the **Error lookup** slide at the end of the Module 3 deck.
