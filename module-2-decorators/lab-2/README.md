# Lab 2: Upgrade your sari-sari store inventory

**Goal:** Add shared class attributes, a static helper, a class-method constructor, a read-only property and a price setter that refuses bad data.

| Module | Time | You need |
|---|---|---|
| 2 · Decorators | about 30 minutes | Your Lab 1 inventory.py (or the Lab 1 solution) |

**You will use:** class attributes, `@staticmethod`, `@classmethod`, `cls`, `@property`, `@price.setter`, `ValueError`

## Setup

*3 min*

Make a **module2** folder and copy your Lab 1 **inventory.py** into it, so your Lab 1 work stays safe. If your Lab 1 file is not finished, use the starter code below instead: it is the Lab 1 solution with TODOs added.

**Windows · PowerShell or Command Prompt**

```bash
mkdir C:\module2
copy C:\module1\inventory.py C:\module2\
cd C:\module2
python inventory.py
```

**macOS / Linux · Terminal**

```bash
mkdir ~/module2
cp ~/module1/inventory.py ~/module2/
cd ~/module2
python3 inventory.py
```

> [!TIP]
> In this lab, keep only the **Product** class and the lines that make egg, noodles and kape. Delete the rest of your Lab 1 code: the other test code, mark_down() and the Customer class. Each step tells you exactly which test code to use.

## Starter code

The same code is in [`inventory.py`](inventory.py), ready to copy or download.

**inventory.py · starter (Lab 1 solution + TODOs)**

```python
# Lab 2 - Upgrade your sari-sari store inventory
# Start: this is the Lab 1 solution. Add the TODOs in order.


class Product:
    # TODO (Step 2): add class attributes VAT_RATE = 0.12 and count = 0

    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock
        # TODO (Step 2): add 1 to Product.count

    # TODO (Step 2): add @staticmethod peso(amount)
    # TODO (Step 3): add @classmethod from_csv(cls, line)

    def can_sell(self, qty):
        return qty > 0 and qty <= self.stock

    def sell(self, qty):
        if not self.can_sell(qty):
            return 0.0              # refuse: nothing is sold
        self.stock = self.stock - qty
        return self.price * qty

    def restock(self, qty):
        self.stock = self.stock + qty

    def stock_value(self):          # TODO (Step 4): make this a @property
        return self.price * self.stock

    # TODO (Step 4): make price a @property with a setter

    def __str__(self):              # TODO (Step 2): use Product.peso()
        return f"{self.name} - ₱{self.price:,.2f}"

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.price == other.price


# ---------- Test code: write it below this line ----------
egg = Product("Egg", 9.00, 30)
noodles = Product("Pancit Canton", 15.00, 40)
kape = Product("Kape 3-in-1", 8.00, 50)
```

## Steps

### Step 1: Open the file and run it

Run the starter. It makes 3 products and prints nothing. That is correct.

**Windows · PowerShell or Command Prompt**

```bash
python inventory.py
```

**macOS / Linux · Terminal**

```bash
python3 inventory.py
```

### Step 2: Class attributes, a product counter and @staticmethod peso()

A **class attribute** is written in the class body, not on `self`. Every product shares it. Add `VAT_RATE = 0.12` and `count = 0` just under `class Product:`. In `__init__`, add 1 to `Product.count`.

A **static method** is a helper that needs no object. Write `peso(amount)` that returns text like `₱1,450.00`. Then make `__str__` use `Product.peso(self.price)`.

**Pattern**

```python
class Product:
    VAT_RATE = 0.12
    count = 0

    def __init__(self, name, price, stock):
        ...
        Product.count = Product.count + 1    # not self.count

    @staticmethod
    def peso(amount):        # no self!
        return ...
```

Test code below the three products:

**Test code**

```python
print("Products made:", Product.count)
print(egg)
print(Product.peso(1450))
with_vat = egg.price * (1 + Product.VAT_RATE)
print("Egg with VAT:", Product.peso(with_vat))
```

**▶ Expected output**

```text
Products made: 3
Egg - ₱9.00
₱1,450.00
Egg with VAT: ₱10.08
```

> [!TIP]
> Why `Product.count = …` and not `self.count = …`? Writing to `self.count` makes a **new** attribute on that one product, and the shared counter stays at 0.

### Step 3: @classmethod from_csv(): make products from lines of text

A **class method** gets the class itself as `cls`. It is perfect for a second way to build an object. `from_csv("Sardines,24.50,36")` should split the text at the commas, convert price to `float` and stock to `int`, and return `cls(name, price, stock)`.

**Pattern**

```python
    @classmethod
    def from_csv(cls, line):
        name, price, stock = line.split(",")
        return cls(...)          # remember float() and int()
```

**Replace** the Step 2 test code with this:

**Test code · replaces Step 2's**

```python
lines = ["Sardines,24.50,36", "Soap,28.50,20", "Rice (1 kg),52.00,50"]
loaded = []
for line in lines:
    loaded.append(Product.from_csv(line))

for product in loaded:
    print(product, "| stock:", product.stock)
print("Products made:", Product.count)
```

**▶ Expected output**

```text
Sardines - ₱24.50 | stock: 36
Soap - ₱28.50 | stock: 20
Rice (1 kg) - ₱52.00 | stock: 50
Products made: 6
```

> [!TIP]
> Products made is **6**: the 3 made directly plus the 3 from `from_csv()`. `cls(...)` calls `__init__`, so the counter still works.

### Step 4: Make stock_value a @property and protect price with a setter

Put `@property` above `def stock_value(self):`. Now you read it like an attribute: `egg.stock_value`, with **no ()**.

Then make `price` a property. The real value lives in `self._price`. The setter runs on every `egg.price = …`, **including the one inside `__init__`**, and raises `ValueError("Price cannot be negative")` for a value below 0.

**Pattern**

```python
    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ...
        self._price = value      # underscore!
```

**Add** this test code at the bottom:

**Test code · add at the bottom**

```python
print(f"Egg stock value: {Product.peso(egg.stock_value)}")
egg.price = 9.50          # goes through the setter
print(egg)
egg.price = -5            # refused: raises ValueError
```

**▶ Expected output**

```text
Sardines - ₱24.50 | stock: 36
Soap - ₱28.50 | stock: 20
Rice (1 kg) - ₱52.00 | stock: 50
Products made: 6
Egg stock value: ₱270.00
Egg - ₱9.50
Traceback (most recent call last):
  File "C:\module2\inventory.py", line 71, in <module>
    egg.price = -5            # refused: raises ValueError
    ^^^^^^^^^
  File "C:\module2\inventory.py", line 43, in price
    raise ValueError("Price cannot be negative")
ValueError: Price cannot be negative
```

> [!WARNING]
> The traceback is the **goal** here: your setter stopped a bad price. Your line numbers may differ. After you have seen it, put `#` in front of `egg.price = -5` so the file runs with no errors. In Module 4 you will learn to catch this error with try/except.

**✓ Done when**

- [ ] The file runs with no errors (with the -5 test line commented out)
- [ ] `Product.count` matches the number of products made
- [ ] `print(product)` shows pesos like **Egg - ₱9.00**
- [ ] `product.stock_value` works with no ()
- [ ] `product.price = -5` raises ValueError

## Challenge (optional)

*10 min*

- Add a property `price_with_vat` that returns the price plus 12% VAT. `Soap` at ₱28.50 should show **₱31.92**.
- Give `stock` a setter too, so stock can never go below 0 (raise `ValueError("Stock cannot go below 0")`).
- Test it: make Soap with 20 in stock, sell 15, print the stock, then print `soap.sell(10)`. After that, try `soap.stock = -3`. Which one does `sell()` refuse, and which one does the setter refuse?

## Think about it

**1.** Why is `peso()` a static method and not a normal method?

**2.** In `from_csv()`, why write `cls(...)` instead of `Product(...)`?

**3.** `__init__` says `self.price = price`. Why does `Product("Egg", -5, 30)` also raise ValueError?

## Check your answers

Try every step yourself first. Then open **[the answers, explained](solution)**. For each part you will see the code, how it works, and why it is written that way.

## Common errors in this lab

| Last line of the error (or what you see) | Usual cause | Fix |
|---|---|---|
| `TypeError: 'float' object is not callable` | `egg.stock_value()` with () after it became a property | Read it with no (): `egg.stock_value` |
| `RecursionError: maximum recursion depth exceeded` | The setter does `self.price = value`, which calls the setter again | Store it in `self._price` |
| `TypeError: Product.from_csv() takes 1 positional argument but 2 were given` | `cls` missing from the class method | `def from_csv(cls, line):` |
| `TypeError: '<' not supported between instances of 'str' and 'int'` | `from_csv()` passed the price as text, so the setter compared `"24.50" < 0` | Convert: `float(price)` |
| `NameError: name 'self' is not defined` | `self` used inside a static method | A static method has no self. Pass the value in as a parameter |
| No error, but the counter stays 0 | `self.count = self.count + 1` | `Product.count = Product.count + 1` |

> [!TIP]
> Still stuck? Use the **Error lookup** slide at the end of the Module 2 deck.
