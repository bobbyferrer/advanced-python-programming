# Repair exercise: fix a teammate's class

**Time:** 10 minutes · **You need:** Module 1, Topics 5 to 11

A jeepney makes two trips today. The fare is ₱13. The morning trip has 20 riders and the evening trip has 15.
Your teammate wrote [`trips.py`](trips.py) to print the money collected on each trip. It has **3 bugs**.

1. Copy `trips.py` into your own `module1` folder.
2. Open a terminal in that folder and run the file:

```
python trips.py      # Windows
python3 trips.py     # macOS / Linux
```

You should see an error that ends with:

```text
TypeError: Trip.board() takes 1 positional argument but 2 were given
```

3. Read the last line of the error. Then find the line number above it.
4. Fix that one bug, save the file and run it again. The next bug shows up.
5. The third bug gives **no error message**. Only the output is wrong. Work out both totals by hand, then ask: how many `Trip` objects does this program make?

When all 3 bugs are fixed, it prints:

```text
Cubao - Quiapo: ₱260.00
Quiapo - Cubao: ₱195.00
```

## Done when

- [ ] Your output matches both lines
- [ ] You wrote one sentence for each bug: what was wrong, and why your fix works

Finished? Compare with [the answers, explained](solution).
