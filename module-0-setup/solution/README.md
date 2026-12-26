# Module 0 answers, explained

Try the [exercise](../README.md#7-exercise-repair-the-stores-sales-report) first. The finished file is [daily_sales.py](daily_sales.py).

## Bug 1: a missing colon

```text
    def line_total(item)
                        ^
SyntaxError: expected ':'
```

```python
def line_total(item):
```

**Why:** a line that starts a block, such as `def`, `if` or `for`, ends with a colon. A **SyntaxError** means Python can't read the file, so not even the first line runs.

## Bug 2: "soap" is not "Soap"

```text
    return prices[item] * sold[item]
           ~~~~~~^^^^^^
KeyError: 'soap'
```

```python
sold = {"Rice (1 kg)": 3, "Sardines": 5, "Soap": 2}
```

**Why:** a **KeyError** means the dictionary does not have that key. Capital letters matter, so `"soap"` and `"Soap"` are two different keys. Rice and Sardines still printed, because Python runs line by line until it reaches the error.

## Bug 3: the total is replaced, not added

The program ran, but it said `Total sales: ₱70`. That is only the last item.

```python
    total += amount
```

**Why:** `total = amount` forgets the old total every time the loop repeats. `total += amount` means `total = total + amount`. There is no error message, because the code is valid Python. Only a check by hand finds this kind of bug: 156 + 140 + 70 = 366.

## Your turn: the best seller

```python
total = 0
best_item = ""
best_amount = 0
for item in sold:
    amount = line_total(item)
    print(f"{item}: {sold[item]} x ₱{prices[item]} = ₱{amount}")
    total += amount
    if amount > best_amount:
        best_item = item
        best_amount = amount

print(f"Total sales: ₱{total}")
print(f"Best seller: {best_item} (₱{best_amount})")
```

**Output**

```text
Rice (1 kg): 3 x ₱52 = ₱156
Sardines: 5 x ₱28 = ₱140
Soap: 2 x ₱35 = ₱70
Total sales: ₱366
Best seller: Rice (1 kg) (₱156)
```

**How it works:** the program remembers the best item so far. Each time an item earns more than `best_amount`, that item becomes the new best.

**Why it is written this way:** the program compares amounts, so the answer stays right when the numbers change. Printing `"Rice (1 kg)"` directly would be wrong on another day. Sardines sold the most pieces, but the owner asked for the most pesos.

Your code can look different. It is right if it still gives the correct answer after you change the numbers in `sold`.
