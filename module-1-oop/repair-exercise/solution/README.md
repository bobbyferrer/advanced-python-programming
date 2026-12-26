# Repair exercise answers, explained

Try the [exercise](../README.md) first. The finished file is [trips.py](trips.py).

## Bug 1: self is missing

```text
TypeError: Trip.board() takes 1 positional argument but 2 were given
```

```python
    def board(self, count):
```

**Why:** `morning.board(20)` runs like `Trip.board(morning, 20)`. Python always passes the object first, so that is 2 values. The old `def board(count)` had room for only 1. Slide 44 shows this mistake.

## Bug 2: `__str__` prints instead of returning

```text
TypeError: __str__ returned non-string (type NoneType)
```

```python
    def __str__(self):
        return f"{self.route}: ₱{self.collected():,.2f}"
```

**Why:** `print(morning)` asks `__str__` for some text. A method with no `return` gives back `None`, and `None` is not text. Slide 65 shows this mistake.

## Bug 3: one trip with two names

There is no error now, but both lines are the same and both are wrong:

```text
Quiapo - Cubao: ₱455.00
Quiapo - Cubao: ₱455.00
```

```python
evening = Trip("Quiapo - Cubao", 13.00)
```

Delete the old lines `evening = morning` and `evening.route = "Quiapo - Cubao"`.

**Why:** `evening = morning` does not make a second trip. It gives the same trip a second name. All 35 riders went into that one object: 35 × ₱13 = ₱455. To get a second object, you must call `Trip(...)` again. The correct totals are 20 × ₱13 = ₱260 and 15 × ₱13 = ₱195. Slide 57 shows this mistake.

## How to spot bug 3 next time

- Check one answer by hand. The program will not tell you that it is wrong.
- When two things change together and you did not expect it, look for a plain `=` between two names.
- Print `morning is evening`. If it says `True`, you have one object, not two.
