# Module 5: Try it yourself

Three small tasks from the end of the Module 5 slides. Write down the output you expect, write your code, then open the answer to compare. Each answer explains how the code works and why it is written that way.

These tasks change your PesoWallet project from [checkpoint-2](../checkpoint-2). The answers are **parts of files**, to paste into your own project.

## Task 1: template

In `dashboard.html`, show how many contacts you have, like **5 contacts**. Next to each recent transaction, show its kind label: **Send money**.

*Hint: a filter, and `get_kind_display`.*

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide91_task1_dashboard.html](slide91_task1_dashboard.html). The icons and amounts are left out here to keep it short; keep them in yours.

```html
<!-- file: wallet/templates/wallet/dashboard.html -->
<h2>Send again · {{ contacts|length }} contacts</h2>

<!-- … and inside {% for tx in recent %} … -->
<span class="tx-main">
  <strong>{{ tx.title }}</strong>
  <small>{{ tx.get_kind_display }} ·
         {{ tx.created_at|date:"M j, Y" }}</small>
</span>
```

**How it works**

1. `|length` is a filter. It counts the contacts the view sent: 5 with the sample data.
2. Django adds a `get_..._display` method for every field with `choices`. For `kind` it is `get_kind_display`, and it returns the label `Send money`.

**Why it is written this way**

- `{{ tx.kind }}` would show `OUT`, the short value kept in the database. That is good for the computer, not for the reader.
- The view already sends `contacts`, so the count belongs in the template and the view does not change.
- Templates never use `()`. Django calls the method for you.

</details>

## Task 2: model (Module 2)

Add a class attribute `BIG_AMOUNT = Decimal("1000.00")` and a `@property is_big` to `Transaction`. Test it in the shell. Does it need a migration?

*Hint: compare `self.amount`.*

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide92_task2_models.py](slide92_task2_models.py).

```python
# file: wallet/models.py
from decimal import Decimal   # top of the file

class Transaction(TimeStampedModel):
    BIG_AMOUNT = Decimal("1000.00")
    # … fields and other methods stay the same …

    @property
    def is_big(self):
        return self.amount >= self.BIG_AMOUNT
```

In the shell, `Transaction.objects.get(pk=2).is_big` is `False` (₱500), and for `pk=1` it is `True` (₱15,000).

**How it works**

1. `BIG_AMOUNT` is one value shared by every transaction.
2. `is_big` compares this transaction's amount with it and returns `True` or `False`.
3. In a template you can write `{% if tx.is_big %}`.

**Why no migration is needed**

- Only **fields**, like `models.CharField(...)`, become columns. A plain class attribute and a property are ordinary Python, so `makemigrations` says `No changes detected`.
- `Decimal("1000.00")` is written with quotes so the value is exact. The amount field is also a `Decimal`, so both sides are the same type.
- The number has a name and one home. You can change what "big" means in one line.

</details>

## Task 3: admin

In the transactions admin, let yourself fix an amount right in the list, and add a filter **By contact** next to **By kind**.

*Hint: `list_editable`, and the ForeignKey field name.*

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide93_task3_admin.py](slide93_task3_admin.py).

```python
# file: wallet/admin.py
@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ["created_at", "kind", "amount", "contact", "note"]
    list_editable = ["amount"]
    list_filter = ["kind", "contact"]
```

**How it works**

1. `list_editable = ["amount"]` turns the amount column into input boxes, with one Save button at the bottom.
2. `"contact"` in `list_filter` adds a filter with every contact in it.

**Why it is written this way**

- You only set class attributes. `ModelAdmin` already has the code for editing and filtering, and your class inherits it (Module 3).
- A field in `list_editable` must also be in `list_display`, because Django can only edit a column that is shown. If it is missing, you get error `admin.E122`.
- `created_at` stays first. By default the first column is the link that opens the row, so it can't also be an input box.

</details>
