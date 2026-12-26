# Lab 1 answers, explained

This page has the answer to every step of [Lab 1](../README.md), how it works, and why it is written that way. Try the lab first.

If your output matches, your answer is right, even if your code looks a little different.

## Step 1: Open the file and run it once

There is nothing to write in this step. The starter file has a class with only `pass` in it, so Python reads the file, makes the class and stops. **No output and no error is the right result.**

## Step 2: The Product class and 3 products

Full file: [step_2.py](step_2.py)

```python
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock


egg = Product("Egg", 9.00, 30)
noodles = Product("Pancit Canton", 15.00, 40)
kape = Product("Kape 3-in-1", 8.00, 50)
```

**Output**

```text
Egg 9.0 30
Pancit Canton 15.0 40
Kape 3-in-1 8.0 50
```

**How it works**

1. `Product("Egg", 9.00, 30)` makes a new, empty object. Python then runs `__init__` for you and passes that new object in as `self`.
2. `self.name = name` saves the value **on the object**. The `name` on the right is the parameter; `self.name` on the left is the attribute that stays.
3. Each call to `Product(...)` makes a separate object, so `egg.stock` and `kape.stock` never mix.

**Why it is written this way**

- Parameters disappear when a function ends. Without the `self.` lines, the name, price and stock would be lost as soon as `__init__` finished, and `egg.name` would raise `AttributeError`.
- Asking for all three values in `__init__` means nobody can make a half-finished product. If you leave one out, Python stops you right away with a `TypeError`.

## Step 3: can_sell(), sell(), restock() and stock_value()

Full file: [step_3.py](step_3.py)

```python
    def can_sell(self, qty):
        return qty > 0 and qty <= self.stock

    def sell(self, qty):
        if not self.can_sell(qty):
            return 0.0              # refuse: nothing is sold
        self.stock = self.stock - qty
        return self.price * qty  # amount to collect

    def restock(self, qty):
        self.stock = self.stock + qty

    def stock_value(self):
        return self.price * self.stock
```

**Output**

```text
Sold 6 eggs. Collect ₱54.00
Eggs left: 24
Sell 100 eggs: 0.0
Eggs left: 24
Eggs after restock: 36
Kape stock value: ₱400.00
```

**How it works**

1. `egg.sell(6)` runs like `Product.sell(egg, 6)`. The object before the dot becomes `self`.
2. `can_sell(6)` asks two questions: is 6 more than 0, and do we have at least 6? Both are true, so it returns `True`.
3. `self.stock = self.stock - qty` reads the old stock (30), takes away 6 and saves 24 back on the same egg.
4. `return self.price * qty` hands back the money to collect: 6 × ₱9.00 = ₱54.00. The test code saves it in `amount`.
5. `egg.sell(100)` is refused. `can_sell(100)` is `False`, so `return 0.0` ends the method before the stock changes. That is why 24 eggs are still left.
6. After `egg.restock(12)`, the stock is 24 + 12 = 36. The kape stock is worth 50 × ₱8.00 = ₱400.00.

**Why it is written this way**

- Without the check, `egg.sell(100)` would leave **-76 eggs** and still ask the customer to pay ₱900.00. A negative or zero quantity is refused too.
- The check comes **first**, before anything changes. If it came after the subtraction, the stock would already be wrong.
- `can_sell()` is its own method, so other code can ask the same question. You use it again in Step 6.
- `sell()` **returns** the amount instead of printing it. The caller can then print it, add it to a daily total or save it. A method that only prints can't be reused like that.
- `stock_value()` works out the value each time it is called. If you saved it once as an attribute, it would be wrong after the next sale.

## Step 4: `__str__` and `__eq__`

Full file: [step_4.py](step_4.py)

```python
    def __str__(self):
        return f"{self.name} - ₱{self.price:,.2f}"

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.price == other.price
```

**Output**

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

**How it works**

1. `print(product)` needs text, so Python calls `__str__` and prints the string it returns. `:,.2f` adds a comma for thousands and always shows 2 decimals.
2. `egg == other_egg` runs `egg.__eq__(other_egg)`. The names match **and** the prices match, so the answer is `True`.
3. `egg is other_egg` does not use `__eq__` at all. It asks if both names point to the same object. Two calls to `Product(...)` made two objects, so the answer is `False`.
4. `egg == noodles` is `False` because the names are different.

**Why it is written this way**

- `__str__` must `return` the text. If you `print()` inside it, it returns `None`, and you get `TypeError: __str__ returned non-string (type NoneType)`.
- Stock is left out of `__eq__` on purpose. An egg at ₱9.00 is the same product whether 30 or 100 are left. **You** decide what "equal" means for your class.
- The `isinstance` check comes first so that `egg == "Egg"` does not crash looking for `"Egg".name`. Returning `NotImplemented` tells Python "I don't know how to compare these", and Python then answers `False`.

## Step 5: Write mark_down()

Full file: [step_5.py](step_5.py)

```python
def mark_down(product, pesos):
    product.price = product.price - pesos


print("--- Passing by reference ---")
print("Before:", egg)
mark_down(egg, 1.00)
print("After:", egg)
```

**Output (last 3 lines)**

```text
--- Passing by reference ---
Before: Egg - ₱9.00
After: Egg - ₱8.00
```

**How it works**

1. `mark_down(egg, 1.00)` does not copy the egg. Inside the function, `product` is a **second name** for the same object.
2. `product.price = ...` changes that one object, so `egg` shows ₱8.00 after the function ends.
3. The function has no `return`. It does not need one, because it changed the object itself.

**Why it matters**

- The rule to remember: **changing an attribute** is seen by everyone who holds the object. **Assigning a new object to the parameter** (`product = Product(...)`) is seen only inside the function. Slides 55 and 56 show that second case.
- This is useful, because one function can update an object that the rest of your program uses. It is also a common source of bugs, when a function changes an object you did not expect it to touch.
- `mark_down()` is a function, not a method, so it has no `self`. You pass the product in yourself.

## Step 6: The Customer class

Full file: [step_6.py](step_6.py)

```python
class Customer:
    def __init__(self, name, limit=300.00):
        self.name = name
        self.limit = limit
        self.balance = 0.0      # every customer starts with no debt

    def buy_on_credit(self, product, qty):
        cost = product.price * qty
        if self.balance + cost > self.limit:
            return False        # over the credit limit
        if not product.can_sell(qty):
            return False        # not enough stock
        self.balance = self.balance + product.sell(qty)
        return True

    def pay(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance = self.balance - amount
        return True

    def __str__(self):
        return f"{self.name} owes ₱{self.balance:,.2f}"
```

**Output (last 8 lines)**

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

Your code may look different. If the 8 lines match, your class follows the rules.

**How it works**

1. Every customer starts with `balance = 0.0`. It is not a parameter, because a new customer owes nothing.
2. Ana buys 5 kg of rice: 5 × ₱52.00 = ₱260.00. That is under her ₱300.00 limit and there is enough rice, so it returns `True` and 5 kg are left.
3. She asks for 1 kg more. ₱260.00 + ₱52.00 = ₱312.00 is over the limit, so it returns `False`. The rice stays at 5.
4. She can't pay ₱500.00, because she only owes ₱260.00. Paying ₱100.00 works and leaves ₱160.00.
5. Ben has a ₱1,000.00 limit, so 8 kg (₱416.00) is within it. But only 5 kg are left, so `can_sell(8)` refuses.

**Why it is written this way**

- Both checks come **before** any change. If you sell first and check the limit after, a refused customer still takes the rice out of your stock.
- `buy_on_credit()` calls `product.can_sell()` and `product.sell()`. The customer does not change `product.stock` itself, so the stock rule stays in one place.
- `self.balance + product.sell(qty)` uses the amount that `sell()` returned. This is why `sell()` returns it instead of printing it.
- PesoWallet uses the same idea in Module 6. `Wallet.pay()` checks the balance before it takes any money.

## Challenge: the Store class

Full file: [store_challenge.py](store_challenge.py)

```python
class Store:
    def __init__(self, name):
        self.name = name
        self.products = []      # a list of Product objects

    def add(self, product):
        self.products.append(product)

    def total_value(self):
        total = 0
        for product in self.products:
            total = total + product.stock_value()
        return total
```

**Output**

```text
Nena's Store: ₱670.00
After selling 10 eggs: ₱580.00
True
```

**How it works**

1. `self.products = []` gives every store its own empty list. `add()` puts a product in it.
2. `total_value()` loops over the list and lets each product work out its own value: 30 × ₱9.00 + 50 × ₱8.00 = ₱670.00.
3. `egg.sell(10)` leaves 20 eggs, so the new total is 20 × ₱9.00 + ₱400.00 = ₱580.00.

**Why the store's total changed**

- We sold through the `egg` variable and never touched the store. The list does not hold copies. It holds **references** to the same objects, so `store.products[0] is egg` prints `True`. This is Step 5 again.
- `Store` asks each product for `stock_value()` instead of doing `price * stock` itself. If you later change how a product's value is worked out, you change it in one place.
- The list is made inside `__init__`. If you wrote `products = []` in the class body instead, every store would share one list.

## Think about it: answers

**1. In `egg.sell(6)`, what is `self` inside the method?**

`self` is the **egg** object. Python passes the object before the dot as the first argument, so `egg.sell(6)` runs like `Product.sell(egg, 6)`.

**2. Why does `egg == other_egg` print True even though their stock is different?**

Because your `__eq__` only compares **name** and **price**. Stock is not part of the check. You decide what “equal” means.

**3. What would `print(egg)` show if you deleted `__str__`?**

The default text, like `<__main__.Product object at 0x7f…>`: the class name and a memory address. Not useful for a price list.
