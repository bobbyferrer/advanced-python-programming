# Lab 1: Build your own sari-sari store inventory

**Goal:** Write a Product class with a constructor, attributes and methods, then make it print nicely and compare products the right way.

| Module | Time | You need |
|---|---|---|
| 1 · Object-Oriented Programming | about 45 minutes | Python 3.12 or 3.13, any code editor, a terminal |

**You will use:** `class`, `__init__`, `self`, `attributes`, `methods`, `__str__`, `__eq__`, == vs is, passing by reference

## Setup

*5 min*

Make a folder for Module 1 and an empty file named **inventory.py** inside it. You will run the file again and again, so keep the terminal open in that folder.

**Windows · PowerShell or Command Prompt**

```bash
mkdir C:\module1
cd C:\module1
python --version
# create inventory.py in your editor, then:
python inventory.py
```

**macOS / Linux · Terminal**

```bash
mkdir ~/module1
cd ~/module1
python3 --version
# create inventory.py in your editor, then:
python3 inventory.py
```

**Folder tree**

```text
module1/
└── inventory.py      # all your Lab 1 code goes here
```

> [!NOTE]
> You should see **Python 3.12.x** or **3.13.x**. If Windows opens the Microsoft Store instead, Python is not installed or not on PATH. Reinstall it and tick **Add python.exe to PATH**.

## Starter code

The same code is in [`inventory.py`](inventory.py), ready to copy or download.

*copy into inventory.py*

Copy this into **inventory.py**. It already runs (it prints nothing yet). Each **TODO** tells you which step fills it in.

**inventory.py · starter**

```python
# Lab 1 - Sari-sari store inventory
# Run often:  python inventory.py   (macOS/Linux: python3 inventory.py)


class Product:
    # TODO (Step 2): write __init__(self, name, price, stock)
    #                and save all three values on self.
    pass

    # TODO (Step 3): add sell(qty), restock(qty) and stock_value()

    # TODO (Step 4): add __str__ and __eq__


# ---------- Test code: write it below this line ----------
# TODO (Step 2): make 3 products. Sample data you may use:
#   Egg             ₱9.00   30 in stock
#   Pancit Canton   ₱15.00  40 in stock
#   Kape 3-in-1     ₱8.00   50 in stock
```

## Steps

### Step 1: Open the file and run it once

Save the starter code and run it. No output and no error means you are ready.

**Windows · PowerShell or Command Prompt**

```bash
python inventory.py
```

**macOS / Linux · Terminal**

```bash
python3 inventory.py
```

**▶ Expected output**

```text
(nothing: the file runs and prints no lines yet)
```

### Step 2: Write the Product class and make 3 products

Replace `pass` with a constructor. `__init__` runs every time you make a product. It saves the three values on `self`, which is the new object being made.

**Pattern to follow**

```python
class Product:
    def __init__(self, name, price, stock):
        self.name = name     # one line per attribute
        ...
```

Below the test line, make 3 products from your own store (or use the sample data) and print their attributes:

**Test code · add below the test line**

```python
egg = Product("Egg", 9.00, 30)
noodles = Product("Pancit Canton", 15.00, 40)
kape = Product("Kape 3-in-1", 8.00, 50)

print(egg.name, egg.price, egg.stock)
print(noodles.name, noodles.price, noodles.stock)
print(kape.name, kape.price, kape.stock)
```

**▶ Expected output**

```text
Egg 9.0 30
Pancit Canton 15.0 40
Kape 3-in-1 8.0 50
```

> [!TIP]
> Notice `9.0` instead of ₱9.00. Python prints a float with as few digits as it needs. In Step 4 you will fix this with `__str__`.

### Step 3: Add sell(), restock() and stock_value()

A **method** is a function inside a class. Its first parameter is always **self**, so it can read and change that one product. Add these three methods inside the class:

| Method | What it does | Returns |
|---|---|---|
| `sell(qty)` | Takes qty away from the stock | the amount to collect: price × qty |
| `restock(qty)` | Adds qty to the stock | nothing |
| `stock_value()` | Works out what the stock is worth | price × stock |

**Pattern for sell()**

```python
    def sell(self, qty):
        self.stock = self.stock - qty
        return ...          # finish this line
```

Then **replace** the three print lines from Step 2 with this test code:

**Test code · replaces the Step 2 prints**

```python
amount = egg.sell(6)
print(f"Sold 6 eggs. Collect ₱{amount:,.2f}")
print("Eggs left:", egg.stock)

egg.restock(12)
print("Eggs after restock:", egg.stock)
print(f"Kape stock value: ₱{kape.stock_value():,.2f}")
```

**▶ Expected output**

```text
Sold 6 eggs. Collect ₱54.00
Eggs left: 24
Eggs after restock: 36
Kape stock value: ₱400.00
```

> [!TIP]
> `:,.2f` inside an f-string means “comma for thousands, 2 decimal places”. So 1450 prints as 1,450.00.

### Step 4: Add `__str__` and `__eq__`, print every product and compare two

`__str__` decides what `print(product)` shows. It must **return** a string like `Egg - ₱9.00`. `__eq__` decides what `==` means. Two products are equal when they have the same **name** and the same **price**.

**Pattern**

```python
    def __str__(self):
        return f"..."        # Egg - ₱9.00

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return ...           # same name and same price
```

**Add** this test code at the bottom (keep the Step 3 test code):

**Test code · add at the bottom**

```python
print("--- Price list ---")
for product in [egg, noodles, kape]:
    print(product)

other_egg = Product("Egg", 9.00, 100)
print(egg == other_egg)   # same name and price
print(egg is other_egg)   # two different objects
print(egg == noodles)
```

**▶ Expected output**

```text
Sold 6 eggs. Collect ₱54.00
Eggs left: 24
Eggs after restock: 36
Kape stock value: ₱400.00
--- Price list ---
Egg - ₱9.00
Pancit Canton - ₱15.00
Kape 3-in-1 - ₱8.00
True
False
False
```

> [!TIP]
> `==` asks “do they look the same?” and uses your `__eq__`. `is` asks “is this the very same object?” Two products made with two calls to `Product(...)` are never `is`, even if every value matches.

### Step 5: Pass a product to a function (passing by reference)

When you pass an object to a function, Python does **not** copy it. The parameter is a second name for the **same** object, so a change made inside the function is still there afterwards. Giving the parameter a brand-new object is different: that only moves the inner name.

**Add** this code at the bottom (it is not inside the class):

**Test code · add at the bottom**

```python
def mark_down(product, pesos):
    product.price = product.price - pesos


print("--- Passing by reference ---")
print("Before:", egg)
mark_down(egg, 1.00)
print("After:", egg)


def swap_in_new(product):
    product = Product("Duck egg", 14.00, 10)
    print("Inside:", product)


swap_in_new(egg)
print("Outside:", egg)
```

**▶ Expected output (last 5 lines)**

```text
--- Passing by reference ---
Before: Egg - ₱9.00
After: Egg - ₱8.00
Inside: Duck egg - ₱14.00
Outside: Egg - ₱8.00
```

> [!NOTE]
> `mark_down()` changed the real egg: its price is now ₱8.00 everywhere. In `swap_in_new()`, `product = Product(...)` only points the local name at a new object; the egg outside is untouched.

**✓ Done when**

- [ ] The file runs with no errors
- [ ] `print(product)` shows a line like **Egg - ₱9.00**
- [ ] Stock goes down after `sell()` and up after `restock()`
- [ ] Two products with the same data are `==`, but not `is`
- [ ] After `mark_down(egg, 1.00)` the egg prints **Egg - ₱8.00** outside the function too

## Challenge (optional)

*10–15 min*

Write a second class, **Store**, in a new file **store.py**. A store has a `name` and a list `products` that starts empty. Add `add(product)` and `total_value()`, which adds up `stock_value()` of every product. Add an egg and a kape, print the total, then sell 10 eggs **using the egg variable, not the store**, and print the total again.

Predict first: does the store's total change? Why? Then run it. (Hint: the list holds **references** to the same Product objects.)

## Think about it

*answer in your own words*

**1.** In `egg.sell(6)`, what is `self` inside the method?

**2.** Why does `egg == other_egg` print True even though their stock is different?

**3.** What would `print(egg)` show if you deleted `__str__`?

## Check your answers

Try every step yourself first. Then open **[the answers, explained](solution)**. For each part you will see the code, how it works, and why it is written that way.

## Common errors in this lab

| Last line of the error (or what you see) | Usual cause | Fix |
|---|---|---|
| `TypeError: Product() takes no arguments` | `__init__` is misspelled (for example `__int__`) | Two underscores on each side: `__init__` |
| `TypeError: Product.sell() takes 1 positional argument but 2 were given` | `self` is missing from the def line | `def sell(self, qty):` |
| `TypeError: __str__ returned non-string (type NoneType)` | `__str__` uses print() instead of return | `return f"..."` |
| `AttributeError: 'Product' object has no attribute 'prce'` | A typo in an attribute name | Match the spelling in `__init__` exactly |
| No error, but you see `<__main__.Product object at 0x…>` | No `__str__`, or it is misspelled | Add `__str__` with two underscores each side |

> [!TIP]
> Still stuck? Find the error on the **Error lookup** slide at the end of the Module 1 deck, then read the matching **Common mistake** slide.
