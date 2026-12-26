# Module 6: Try it yourself

Three small tasks from the end of the Module 6 slides. Write down the output you expect, write your code, then open the answer to compare. Each answer explains how the code works and why it is written that way.

These tasks change your PesoWallet project from [checkpoint-4](../checkpoint-4). The answers are **parts of files**, to paste into your own project.

## Task 1: template

On the contact page, add a **← Back to home** link at the top, and show how many transfers there are, like **3 transfers** (or **1 transfer**).

*Hint: the `{% url %}` tag, and the `length` and `pluralize` filters.*

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide80_task1_contact_detail.html](slide80_task1_contact_detail.html). Keep the rest of your file as it is, where you see `…`.

```html
<!-- wallet/templates/wallet/contact_detail.html -->
{% block content %}
<p><a href="{% url 'wallet:dashboard' %}">← Back to home</a></p>

<section class="card profile">
  …
</section>

<section class="card">
  <h2>Money sent to {{ contact.name }}</h2>
  <p class="muted">{{ transactions|length }}
    transfer{{ transactions|length|pluralize }}</p>
  <ul class="tx-list">
```

**How it works**

1. `{% url 'wallet:dashboard' %}` builds the address of the home page from its name in `urls.py`.
2. `transactions|length` counts the rows the view sent: 1 for Maria Santos in the sample data.
3. `|pluralize` adds an `s` unless the number is 1.

**Why it is written this way**

- Use the URL name, not `href="/"`. If the home page moves later, the link still works.
- `pluralize` saves you an `{% if %}` that writes the word twice. It also gives the correct "0 transfers".

</details>

## Task 2: validation (Module 4)

Change `SendMoneyForm.clean_amount()` so a send above ₱5,000 shows **You can send at most ₱5,000 at a time.**

> **Practice only:** remove this limit before you submit your project. It hides the **Short by** error you need for your screenshot, and the automatic test `test_send_too_much_shows_error` fails while the limit is there.

*Hint: one more `if` and one more `raise`, before the `return`.*

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide81_task2_forms.py](slide81_task2_forms.py).

```python
# file: wallet/forms.py
class SendMoneyForm(forms.ModelForm):
    # … Meta and __init__ stay the same …

    def clean_amount(self):
        amount = self.cleaned_data["amount"]
        if amount <= 0:
            raise forms.ValidationError("Amount must be more than ₱0.")
        if amount > 5000:
            raise forms.ValidationError(
                "You can send at most ₱5,000 at a time.")
        return amount
```

**How it works**

1. The method checks the smallest amount first, then the biggest. The first `raise` stops it.
2. Django catches the `ValidationError` and shows the text under Amount.
3. `is_valid()` is then `False`, so the view never calls `wallet.pay()`, and nothing is saved.

**Why it is written this way**

- The rule is in the form because it is about **what a visitor may type** in one send. "Not enough balance" is a rule of the wallet itself, so that one is in the model.
- `return amount` stays the last line. It runs only when both checks pass, and without it the amount would become `None`.
- No migration is needed, because forms do not change tables.

</details>

## Task 3: ListView

Show 3 transactions per page on the history, so the sample data gives **Page 1 of 3**.

*Hint: one attribute changes. The template already has the Newer / Older links.*

<details>
<summary><b>Show the answer and why it works</b></summary>

File: [slide82_task3_views.py](slide82_task3_views.py). Keep `get_queryset()` and `get_context_data()` as they are.

```python
# file: wallet/views.py
class TransactionListView(ListView):
    model = Transaction
    template_name = "wallet/transaction_list.html"
    context_object_name = "transactions"
    paginate_by = 3
```

**How it works**

1. `paginate_by = 3` tells `ListView` to send only 3 rows at a time. 7 rows make 3 pages: 3 + 3 + 1.
2. `ListView` reads `?page=2` from the address and sends `page_obj`, which the Newer and Older links use.
3. A page that does not exist, like `?page=9`, gives a 404 page.

**Why one line is enough**

- All the paging code is in the parent class. You change a class attribute, and the inherited methods use your value (Modules 2 and 3).
- The template asks `page_obj.has_other_pages` before it shows the links, so it works with any page size.

</details>
