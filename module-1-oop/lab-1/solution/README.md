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

## Step 3: sell(), restock() and stock_value()

Full file: [step_3.py](step_3.py)

```python
    def sell(self, qty):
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
Eggs after restock: 36
Kape stock value: ₱400.00
```

**How it works**

1. `egg.sell(6)` runs like `Product.sell(egg, 6)`. The object before the dot becomes `self`.
2. `self.stock = self.stock - qty` reads the old stock (30), takes away 6 and saves 24 back on the same egg.
3. `return self.price * qty` hands back the money to collect: 6 × ₱9.00 = ₱54.00. The test code saves it in `amount`.
4. After `egg.restock(12)`, the stock is 24 + 12 = 36. The kape stock is worth 50 × ₱8.00 = ₱400.00.

**Why it is written this way**

- `sell()` **returns** the amount instead of printing it. The caller can then print it, add it to a daily total or save it. A method that only prints can't be reused like that.
- `restock()` returns nothing because its whole job is to change the stock. There is no answer to give back.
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

## Step 5: Passing by reference

Full file: [step_5.py](step_5.py)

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

**Output (last 5 lines)**

```text
--- Passing by reference ---
Before: Egg - ₱9.00
After: Egg - ₱8.00
Inside: Duck egg - ₱14.00
Outside: Egg - ₱8.00
```

**How it works**

1. `mark_down(egg, 1.00)` does not copy the egg. Inside the function, `product` is a **second name** for the same object.
2. `product.price = ...` changes that one object, so `egg` shows ₱8.00 after the function ends.
3. In `swap_in_new()`, `product = Product("Duck egg", ...)` makes a **new** object and moves the name `product` to it. The name `egg` outside still points to the old one, so nothing changes outside.

**Why it matters**

- The rule to remember: **changing an attribute** is seen by everyone who holds the object. **Assigning a new object to the parameter** is seen only inside the function.
- This is useful, because one function can update an object that the rest of your program uses. It is also a common source of bugs, when a function changes an object you did not expect it to touch.
- If you want `swap_in_new()` to change what `egg` is, it must `return` the new product, and the caller must write `egg = swap_in_new(egg)`.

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
