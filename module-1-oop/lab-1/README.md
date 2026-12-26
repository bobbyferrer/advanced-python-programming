# Lab 1: Build your own sari-sari store inventory

**Goal:** Write a Product class that sells, restocks and refuses impossible sales. Then build a Customer class for store credit on your own, with no steps.

| Module | Time | You need |
|---|---|---|
| 1 · Object-Oriented Programming | about 45 minutes | Python 3.12 or 3.13, any code editor, a terminal |

**You will use:** `class`, `__init__`, `self`, `attributes`, `methods`, `__str__`, `__eq__`, == vs is, passing by reference, default values

## Setup

*3 min*

Make a folder for Module 1 and copy the starter file from your course files into it. You will run the file again and again, so keep the terminal open in that folder.

**Windows · PowerShell or Command Prompt**

```bash
mkdir C:\module1
cd C:\module1
copy C:\python-course\advanced-python-programming\module-1-oop\lab-1\inventory.py .
python --version
python inventory.py
```

**macOS / Linux · Terminal**

```bash
mkdir ~/module1
cd ~/module1
cp ~/python-course/advanced-python-programming/module-1-oop/lab-1/inventory.py .
python3 --version
python3 inventory.py
```

**Folder tree**

```text
module1/
└── inventory.py      # all your Lab 1 code goes here
```

> [!TIP]
> The dot at the end of the copy line means “into this folder”. If the module1 folder is already there, skip the mkdir line. No course files? Make an empty **inventory.py** and copy the starter code below into it.

> [!NOTE]
> You should see **Python 3.12.x** or **3.13.x**. If Windows opens the Microsoft Store instead, Python is not installed or not on PATH. Reinstall it and tick **Add python.exe to PATH**.

## Starter code

The same code is in [`inventory.py`](inventory.py), ready to copy or download.

*already in inventory.py*

This is what **inventory.py** looks like now. It already runs (it prints nothing yet). Each **TODO** tells you which step fills it in.

**inventory.py · starter**

```python
# Lab 1 - Sari-sari store inventory
# Run often:  python inventory.py   (macOS/Linux: python3 inventory.py)


class Product:
    # TODO (Step 2): write __init__(self, name, price, stock)
    #                and save all three values on self.
    pass

    # TODO (Step 3): add can_sell(qty), sell(qty), restock(qty)
    #                and stock_value()

    # TODO (Step 4): add __str__ and __eq__


# ---------- Test code: write it below this line ----------
# TODO (Step 2): make these 3 products. Later steps use them:
#   Egg             ₱9.00   30 in stock
#   Pancit Canton   ₱15.00  40 in stock
#   Kape 3-in-1     ₱8.00   50 in stock
#
# TODO (Step 5): write the function mark_down(product, pesos)
# TODO (Step 6): write the class Customer, on your own
```

## Steps

### Step 1: Open the file and run it once

Open **inventory.py** in your editor, then run it. No output and no error means you are ready.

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

Below the test line, make these 3 products and print their attributes. Keep the names **egg**, **noodles** and **kape**, because later steps use them. You can add your own products after them:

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

### Step 3: Add can_sell(), sell(), restock() and stock_value()

A **method** is a function inside a class. Its first parameter is always **self**, so it can read and change that one product. Add these four methods inside the class:

| Method | What it does | Returns |
|---|---|---|
| `can_sell(qty)` | Checks that qty is more than 0 and not more than the stock | True or False |
| `sell(qty)` | If `can_sell(qty)` is False, sells nothing. If it is True, takes qty away from the stock | 0.0, or the amount to collect: price × qty |
| `restock(qty)` | Adds qty to the stock | nothing |
| `stock_value()` | Works out what the stock is worth | price × stock |

**Pattern for sell()**

```python
    def sell(self, qty):
        if not self.can_sell(qty):   # call your other method with self
            return ...               # refuse: nothing is sold
        self.stock = self.stock - qty
        return ...                   # the amount to collect
```

Then **replace** the three print lines from Step 2 with this test code:

**Test code · replaces the Step 2 prints**

```python
amount = egg.sell(6)
print(f"Sold 6 eggs. Collect ₱{amount:,.2f}")
print("Eggs left:", egg.stock)

print("Sell 100 eggs:", egg.sell(100))   # refused: only 24 left
print("Eggs left:", egg.stock)

egg.restock(12)
print("Eggs after restock:", egg.stock)
print(f"Kape stock value: ₱{kape.stock_value():,.2f}")
```

**▶ Expected output**

```text
Sold 6 eggs. Collect ₱54.00
Eggs left: 24
Sell 100 eggs: 0.0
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
Sell 100 eggs: 0.0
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

### Step 5: Write a function that changes a product (passing by reference)

When you pass an object to a function, Python does **not** copy it. The parameter is a second name for the **same** object, so a change made inside the function is still there afterwards.

At the bottom of the file, outside the class, **write a function** named `mark_down(product, pesos)`. It lowers the price of the product by that many pesos. It returns nothing. Then add this test code below your function:

**Test code · add below your function**

```python
print("--- Passing by reference ---")
print("Before:", egg)
mark_down(egg, 1.00)
print("After:", egg)
```

**▶ Expected output (last 3 lines)**

```text
--- Passing by reference ---
Before: Egg - ₱9.00
After: Egg - ₱8.00
```

> [!NOTE]
> Your function changed the real egg: its price is now ₱8.00 everywhere. There is no `return`, because the change is made on the object itself.

### Step 6: Your turn: store credit, with no steps

**About 13 minutes. Write this one alone.** The store lets regular customers buy now and pay later. The owner told you the rules:

- Every customer has a **name**, a credit **limit** and a **balance** (what they owe now). A new customer owes nothing.
- The limit is **₱300** unless the owner gives a different one.
- `buy_on_credit(product, qty)` adds the cost to the balance and takes the items out of the stock. It returns True.
- The sale is refused if the customer would owe more than the limit, or if the store does not have enough stock. Then **nothing changes** and it returns False.
- `pay(amount)` lowers the balance and returns True. It refuses 0 or less, and more than the customer owes. Then it returns False.
- `print(ana)` shows a line like `Ana owes ₱260.00`.

Write a class named **Customer** at the bottom of inventory.py. Use the `Product` methods you already have. Then add this test code below it:

**Test code · add below your class**

```python
print("--- Store credit ---")
rice = Product("Rice (1 kg)", 52.00, 10)
ana = Customer("Ana")
print(ana.buy_on_credit(rice, 5), rice.stock)
print(ana.buy_on_credit(rice, 1), rice.stock)
print(ana)
print(ana.pay(500.00), ana.pay(100.00))
print(ana)

ben = Customer("Ben", 1000.00)
print(ben.buy_on_credit(rice, 8), rice.stock)
print(ben)
```

**▶ Expected output (last 8 lines)**

```text
--- Store credit ---
True 5
False 5
Ana owes ₱260.00
False True
Ana owes ₱160.00
False 5
Ben owes ₱0.00
```

> [!TIP]
> Stuck for more than 5 minutes? Write only the constructor first and print the balance. Then add one method at a time.

> [!NOTE]
> In Module 6, your PesoWallet app uses the same idea: a wallet with a balance and a limit that refuses a payment it can’t make.

**✓ Done when**

- [ ] The file runs with no errors
- [ ] `print(product)` shows a line like **Egg - ₱9.00**
- [ ] `egg.sell(100)` is refused and the stock does not change
- [ ] Two products with the same data are `==`, but not `is`
- [ ] After `mark_down(egg, 1.00)` the egg prints **Egg - ₱8.00** outside the function too
- [ ] Your Customer class prints the 8 store credit lines, and you wrote it without the answers

## Challenge (optional)

*10–15 min*

Write one more class, **Store**, in a new file **store_challenge.py**. Copy your `Product` class into the new file first, without the test code. A store has a `name` and a list `products` that starts empty. Add `add(product)` and `total_value()`, which adds up `stock_value()` of every product. Add an egg and a kape, print the total, then sell 10 eggs **using the egg variable, not the store**, and print the total again.

Predict first: does the store's total change? Why? Then run it. (Hint: the list holds **references** to the same Product objects.)

**▶ Expected output (check it after your prediction)**

```text
Nena's Store: ₱670.00
After selling 10 eggs: ₱580.00
```

## Think about it

*homework · answer in your own words*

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
| `NameError: name 'egg' is not defined` | The test code uses egg, noodles and kape, but your products have other names | Keep the three products from Step 2 |
| `NameError: name 'can_sell' is not defined` | `can_sell(qty)` is called without the object | Inside Product write `self.can_sell(qty)`. Inside Customer write `product.can_sell(qty)` |
| `TypeError: __str__ returned non-string (type NoneType)` | `__str__` uses print() instead of return | `return f"..."` |
| `AttributeError: 'Product' object has no attribute 'prce'` | A typo in an attribute name | Match the spelling in `__init__` exactly |
| No error, but you see `<__main__.Product object at 0x…>` | No `__str__`, or it is misspelled | Add `__str__` with two underscores each side |

> [!TIP]
> Still stuck? Find the error on the **Error lookup** slide at the end of the Module 1 deck, then read the matching **Common mistake** slide.
