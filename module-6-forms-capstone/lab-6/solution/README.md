# Lab 6 answers, explained

This page has the answer to every step of [Lab 6](../README.md), how it works, and why it is written that way. Try the lab first.

The Lab 6 exercise gives you every file, so there is no hidden code here. This page explains **how each part works and why it is built that way**. The finished code is in [checkpoint-3](../../checkpoint-3) (end of Part B), [cash-in-version-1](../../cash-in-version-1) (Step 13) and [checkpoint-4](../../checkpoint-4) (the finished app).

## Part A: History, receipts and contact pages (Steps 1 to 6)

### get_absolute_url()

```python
    def get_absolute_url(self):
        return reverse("wallet:contact_detail", args=[self.slug])
```

**How it works**

1. `reverse()` looks up the URL named `contact_detail` and puts the slug in it: `/contacts/maria-santos/`.
2. A template writes `{{ contact.get_absolute_url }}`, and `redirect(saved)` calls the same method for you.

**Why it is written this way**

- The address is worked out in **one** place. If you change it in `urls.py`, every link and redirect follows.
- Contacts use a slug because `/contacts/maria-santos/` is easy to read. A transaction has no name of its own, so it uses its number (`pk`).

### The three views

```python
class TransactionListView(ListView):
    model = Transaction
    template_name = "wallet/transaction_list.html"
    context_object_name = "transactions"
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset().select_related("contact")
        kind = self.request.GET.get("kind")
        if kind in Transaction.Kind.values:
            queryset = queryset.filter(kind=kind)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["kind"] = self.request.GET.get("kind", "")
        return context
```

**How it works**

1. `ListView` gets the rows, splits them into pages of 10 and sends them to the template as `transactions`.
2. `get_queryset()` starts with the parent's rows. For `/history/?kind=IN`, `request.GET.get("kind")` is `"IN"`, so it keeps only the cash ins.
3. `get_context_data()` also sends the chosen kind, so the template knows which tab to highlight.

**Why it is written this way**

- You override two small methods and inherit everything else. Writing the paging yourself would take many more lines.
- `if kind in Transaction.Kind.values` checks the address before using it. Anyone can type `?kind=abc`. With this check, they just see the full list.

```python
class ContactDetailView(DetailView):
    model = Contact
    template_name = "wallet/contact_detail.html"
    context_object_name = "contact"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["transactions"] = self.object.transactions.all()
        return context
```

**How it works**

1. `DetailView` reads the slug from the address and finds that one contact. It is saved as `self.object`.
2. `self.object.transactions.all()` gets every transaction of that contact. The name `transactions` comes from `related_name="transactions"` in the model.
3. If the slug does not exist, Django raises `Http404` and shows a "Page not found" page.

**Why it is written this way**

- The `Http404` is Module 4 inside Django: the view raises, and Django catches it. You don't need your own `try` here.
- The URL must say `<slug:slug>`. The second `slug` is the name `DetailView` looks for.

## Part B: The wallet's rules (Steps 7 to 10)

### exceptions.py

```python
class WalletError(Exception):
    """Parent of every e-wallet error."""


class InsufficientBalanceError(WalletError):
    """The amount is bigger than the balance."""

    def __init__(self, balance, amount):
        super().__init__(f"Need ₱{amount:,.2f}, have ₱{balance:,.2f}.")
        self.short_by = amount - balance


class LimitExceededError(WalletError):
    """The balance would go over the wallet limit."""
```

These are your Lab 4 classes in a file of their own, so the models raise them and the views catch them by importing the same names.

### top_up() and pay()

```python
    LIMIT = Decimal("100000.00")
```

```python
    def top_up(self, amount):
        if self.balance + amount > Wallet.LIMIT:
            raise LimitExceededError(f"Wallet limit is ₱{Wallet.LIMIT:,.2f}.")
        self.balance = self.balance + amount
        self.save()
```

```python
    def pay(self, amount):
        if amount > self.balance:
            raise InsufficientBalanceError(self.balance, amount)
        self.balance = self.balance - amount
        self.save()
```

**How it works**

1. Each method checks its rule first. If the rule fails, `raise` stops the method.
2. If the rule passes, the balance changes and `self.save()` writes it to the database.

**Why it is written this way**

- **Raise first, change later.** A failed payment never touches the balance. That is what the last line of the shell test proves: it is still ₱13,650.00.
- Without `self.save()`, the new balance exists only in memory. The page would look right once, then go back to the old number.
- The rules are in the **model**, not in the view. The shell, the tests and both forms all follow them, because they all call the same methods.
- `LIMIT` is a `Decimal` because the balance is a `Decimal`. Python does not add a `Decimal` and a `float`; it raises a `TypeError`.

## Part C: The Cash in form (Steps 11 to 14)

### The form

```python
class CashInForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["amount", "note"]
        labels = {"note": "Source (optional)"}

    def clean_amount(self):
        amount = self.cleaned_data["amount"]
        if amount < 100:
            raise forms.ValidationError("The smallest cash in is ₱100.")
        return amount
```

**How it works**

1. `ModelForm` reads the `Transaction` model and builds an input for each field in `fields`.
2. `form.is_valid()` runs Django's own checks first (is it a number?), then your `clean_amount()`.
3. `raise forms.ValidationError(...)` marks the field as wrong. Django catches the error and shows the message under the input.
4. For good input, the method **returns** the value.

**Why it is written this way**

- You don't repeat the field rules. The form takes them from the model, for example the 2 decimal places.
- `kind` is **not** in `fields`. If it were, a visitor could choose it. The view sets it instead.
- Forgetting `return amount` gives `This field cannot be null.`, because the method then returns `None` and Django saves that as the value.

### Version 1 of the view

```python
def cash_in(request):
    wallet = Wallet.get_main()
    form = CashInForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        wallet.top_up(form.cleaned_data["amount"])
        form.instance.kind = Transaction.Kind.CASH_IN
        saved = form.save()
        return redirect(saved)
    return render(request, "wallet/cash_in.html",
                  {"form": form, "wallet": wallet})
```

**How it works**

1. Opening the page is a **GET**. `request.POST` is empty, so `request.POST or None` gives `None`, and the form is blank.
2. Clicking the button is a **POST**. The form holds what was typed.
3. If the data is good: add the money, set the kind, save the row, go to the receipt.
4. If not, the last line shows the same page again. The form now holds the typed values and the errors.

**Why it is written this way**

- One function handles both cases, so the form page and its error messages stay together.
- `{% csrf_token %}` in the template adds a secret value to the form. Django uses it to check that the POST came from your own page and not from another website.
- This version has a gap: a cash in over the limit raises `LimitExceededError`, and nobody catches it, so the visitor sees an error page. Part D fixes that.

### SendMoneyForm

```python
class SendMoneyForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["contact", "amount", "note"]
        labels = {"contact": "Send to", "note": "Message (optional)"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["contact"].required = True

    def clean_amount(self):
        amount = self.cleaned_data["amount"]
        if amount <= 0:
            raise forms.ValidationError("Amount must be more than ₱0.")
        return amount

    def clean_note(self):
        return self.cleaned_data["note"].strip()
```

**Why `__init__` is overridden**

- In the model, the contact may be empty, because a cash in has none. In **this form** it must be filled in. `super().__init__()` builds the fields first, then one line makes `contact` required.
- `clean_note()` removes extra spaces, so `"  Merienda  "` is saved as `Merienda`.

## Part D: Send money, messages and PRG (Steps 15 to 18)

```python
def send_money(request):
    wallet = Wallet.get_main()
    initial = {"contact": Contact.objects.filter(
        slug=request.GET.get("to")).first()}
    form = SendMoneyForm(request.POST or None, initial=initial)
    if request.method == "POST" and form.is_valid():
        amount = form.cleaned_data["amount"]
        contact = form.cleaned_data["contact"]
        try:
            wallet.pay(amount)
        except InsufficientBalanceError as e:
            form.add_error("amount", f"{e} Short by ₱{e.short_by:,.2f}.")
        else:
            form.instance.kind = Transaction.Kind.SEND
            saved = form.save()
            messages.success(request, f"₱{amount:,.2f} sent to {contact}.")
            return redirect(saved)
        finally:
            logger.info("Send attempt: ₱%s to %s", amount, contact)
    return render(request, "wallet/send_money.html",
                  {"form": form, "wallet": wallet})
```

**How it works**

| Block | When it runs | What it does here |
|---|---|---|
| `try` | Always, once the form is valid | `wallet.pay(amount)`, the only risky line |
| `except InsufficientBalanceError as e` | The balance is too small | Puts the message and `e.short_by` under Amount |
| `else` | Nothing was raised | Saves the row, sets the message, redirects |
| `finally` | Always, even after `return` | Writes the attempt to the log |

With ₱13,650.00 in the wallet, sending ₱20,000 raises the error. `short_by` is 20,000 − 13,650 = ₱6,350.00, and the page shows it.

**Why it is written this way**

- Only the line that can fail is in `try`. The save and the message are in `else`, so they can't run after a refused payment.
- `form.add_error()` puts the wallet's error in the same place as the form's own errors. The visitor sees one kind of message and does not care where the rule lives.
- `return redirect(saved)` is the **Post/Redirect/Get** pattern. If you used `render()` here, the browser's last request would still be the POST, and a refresh would send the money **again**. After a redirect, a refresh only loads the receipt again.
- `messages.success()` keeps the note until the next page is shown, then removes it. That is why it survives the redirect but is gone after a refresh.
- `finally` runs even though `else` has a `return`. So successful and refused attempts are both logged.
- `?to=maria-santos` fills in the contact in advance. `.first()` gives `None` if the slug is wrong, so a bad link just opens an empty form.

## Challenge: how much room is left

Files that change: [models.py](../../lab-6-challenge-solution/wallet/models.py) and [cash_in.html](../../lab-6-challenge-solution/wallet/templates/wallet/cash_in.html)

```python
    @property
    def room_left(self):
        return Wallet.LIMIT - self.balance
```

```html
<p class="muted">You can still add
  ₱{{ wallet.room_left|floatformat:"2g" }}.</p>
```

**How it works**

1. `room_left` is the limit minus the balance: 100,000 − 13,650 = ₱86,350.00.
2. `floatformat:"2g"` shows 2 decimals and the commas for thousands.

**Why it is written this way**

- It is a property, so it is worked out again each time and always matches the balance. No column changed, so there is no migration.
- The view already sends `wallet` to the template, so the view does not change at all.
- It uses the same `Wallet.LIMIT` as `top_up()`. The number on the page and the real rule can never disagree.

## Think about it: answers

**1. Why does `send_money()` call `redirect(saved)` after saving instead of `render()`?**

Post/Redirect/Get. After a POST, the browser's last request is that POST, so a refresh would send the money **again**. `redirect()` makes the browser do a fresh GET of the receipt; refreshing that is harmless. It also lets the success message show once.

**2. `wallet.pay()` raises before it changes the balance. What would go wrong if it subtracted first and raised after?**

The balance would already be lower when the exception reaches the view, and `self.save()` might have stored it, so money disappears from a payment that “failed”. Raising first means a failed rule changes nothing.

**3. Where does the text **Short by ₱6,350.00** come from? Name the file, the class and the attribute.**

`wallet/exceptions.py`, class `InsufficientBalanceError`: its `__init__` sets `self.short_by = amount - balance` (20,000 − 13,650). The view reads `e.short_by` in its `except ... as e` block and adds it to the form error.
