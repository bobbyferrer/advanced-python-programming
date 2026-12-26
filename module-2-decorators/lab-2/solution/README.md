# Lab 2 answers, explained

This page has the answer to every step of [Lab 2](../README.md), how it works, and why it is written that way. Try the lab first.

If your output matches, your answer is right, even if your code looks a little different.

## Step 1: Open the file and run it

The starter makes 3 products and prints nothing. That is correct, because there is no `print()` yet.

## Step 2: Class attributes, a counter and peso()

Full file: [step_2.py](step_2.py)

```python
class Product:
    VAT_RATE = 0.12      # class attribute: shared by all products
    count = 0            # how many products were made

    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock
        Product.count = Product.count + 1

    @staticmethod
    def peso(amount):
        return f"₱{amount:,.2f}"
```

**Output**

```text
Products made: 3
Egg - ₱9.00
₱1,450.00
Egg with VAT: ₱10.08
```

**How it works**

1. `VAT_RATE` and `count` sit in the class body, so there is **one** copy that belongs to the class. All products share it.
2. Every new product runs `__init__`, and its last line adds 1 to `Product.count`. Three products were made, so it prints 3.
3. `@staticmethod` tells Python not to pass an object in. That is why `peso(amount)` has no `self`, and you can call it as `Product.peso(1450)`.
4. The egg with VAT is ₱9.00 × 1.12 = ₱10.08.

**Why it is written this way**

- `Product.count = Product.count + 1`, not `self.count = ...`. Assigning to `self.count` makes a **new** attribute on that one product and leaves the shared counter at 0. To change a shared value, write through the class name.
- `VAT_RATE` has a name and one home. If the rate changes, you edit one line instead of looking for every `0.12`.
- `peso()` only formats a number. It needs no product data, so it is static. Keeping it in one place makes every price in the program look the same.

## Step 3: from_csv(), a second way to make a product

Full file: [step_3.py](step_3.py)

```python
    @classmethod
    def from_csv(cls, line):
        name, price, stock = line.split(",")
        return cls(name.strip(), float(price), int(stock))
```

**Output**

```text
Sardines - ₱24.50 | stock: 36
Soap - ₱28.50 | stock: 20
Rice (1 kg) - ₱52.00 | stock: 50
Products made: 6
```

**How it works**

1. `Product.from_csv("Sardines,24.50,36")` is called on the class. `@classmethod` passes the class in as `cls`.
2. `line.split(",")` gives a list of 3 texts, and the 3 names on the left take one each.
3. `float(price)` and `int(stock)` turn text into numbers. `name.strip()` removes extra spaces around the name.
4. `cls(...)` is the same as `Product(...)` here, so `__init__` runs and the counter goes up. 3 products made directly + 3 from text = 6.

**Why it is written this way**

- It is a class method because no product exists yet when you call it. Its job is to **make** one.
- `cls(...)` is better than `Product(...)`. If you later write a child class (Module 3), `Child.from_csv(...)` will build a `Child`.
- The numbers must be converted. Text looks fine when printed, but `"24.50" * 2` gives `"24.5024.50"`, not 49.

## Step 4: stock_value as a property, and a guarded price

Full file: [step_4.py](step_4.py)

```python
    @property
    def stock_value(self):
        return self.price * self.stock

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value
```

**Output (last part)**

```text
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

The error at the end is the **goal** of this step: the setter refused a bad price. Put `#` in front of `egg.price = -5` when you have seen it.

**How it works**

1. `@property` lets you read `egg.stock_value` with no `()`. Python still runs the method each time, so the answer is always up to date: 30 × ₱9.00 = ₱270.00.
2. Reading `egg.price` runs the first `price` method (the getter), which returns `self._price`.
3. Writing `egg.price = 9.50` runs the method under `@price.setter`, with 9.50 as `value`. It passes the check and is saved in `self._price`.
4. `egg.price = -5` fails the check. `raise` stops the method **before** the last line, so the old price stays.

**Why it is written this way**

- The real value lives in `_price`, with an underscore. If the setter wrote `self.price = value`, it would call itself again and again until `RecursionError`.
- `__init__` still says `self.price = price`. That also goes through the setter, so `Product("Egg", -5, 30)` is refused too. One check protects every way of setting a price.
- The rest of the program did not change. Code that used `egg.price` before still works, and now it is safe. That is the main reason to use a property instead of `get_price()` and `set_price()` methods.
- `raise ValueError` is better than printing a warning. A warning can be missed, and the bad price would already be saved.

## Challenge: price_with_vat and a stock setter

Full file: [inventory_challenge.py](inventory_challenge.py)

```python
    @property
    def price_with_vat(self):
        return self.price * (1 + Product.VAT_RATE)

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, value):
        if value < 0:
            raise ValueError("Stock cannot go below 0")
        self._stock = value

    def can_sell(self, qty):
        return qty > 0 and qty <= self.stock

    def sell(self, qty):
        if not self.can_sell(qty):
            return 0.0  # refuse: nothing is sold
        self.stock = self.stock - qty   # goes through the setter
        return self.price * qty
```

**Output**

```text
With VAT: ₱31.92
Stock left: 5
Sell 10 more: 0.0
Traceback (most recent call last):
  File "C:\module2\challenge.py", line 38, in <module>
    soap.stock = -3                         # the setter refuses
    ^^^^^^^^^^
  File "C:\module2\challenge.py", line 20, in stock
    raise ValueError("Stock cannot go below 0")
ValueError: Stock cannot go below 0
```

**How it works**

1. `price_with_vat` is worked out from the price: ₱28.50 × 1.12 = ₱31.92.
2. `soap.sell(15)` sets `self.stock = 20 - 15`. The setter accepts 5.
3. `soap.sell(10)` prints `0.0`. `can_sell(10)` is `False`, so `sell()` refuses and never touches the stock.
4. `soap.stock = -3` skips `sell()`. The setter gets -3 and raises the error.

**Why have both checks?**

- `can_sell()` is a polite answer for a normal situation. A customer asks for too much, you say no, and the program keeps running.
- The setter is the last guard. It stops **every** piece of code that tries to save a negative stock, including code that forgets to ask `can_sell()` first.
- `price_with_vat` has no setter, so nobody can set it by hand and make it disagree with the price.

## Think about it: answers

**1. Why is `peso()` a static method and not a normal method?**

It does not need any product's data. It only formats a number, so it needs neither `self` nor `cls`. Grouping it in the class keeps money formatting in one place.

**2. In `from_csv()`, why write `cls(...)` instead of `Product(...)`?**

`cls` is whatever class called the method. If you later write a child class (Module 3), `Child.from_csv(...)` builds a Child, not a plain Product.

**3. `__init__` says `self.price = price`. Why does `Product("Egg", -5, 30)` also raise ValueError?**

Because `self.price = …` in `__init__` goes through the **setter** too. The check protects every way of setting the price.
