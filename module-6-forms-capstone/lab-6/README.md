# Lab 6: Build PesoWallet Part 2: Checkpoints 3 and 4

**Goal:** Add a History page, a receipt for every transaction and a page for every contact, and teach the wallet its rules with your Lab 4 exceptions (Checkpoint 3). Then add Cash in and Send money forms that validate input, refuse to overspend, show a one-time success message and redirect (Checkpoint 4).

| Module | Time | You need |
|---|---|---|
| 6 · Django Forms and Capstone | about 95 minutes + demo rehearsal | Your PesoWallet Part 1 project from Lab 5 (or [checkpoint-2](../../module-5-django-foundations/checkpoint-2)), with the sample data loaded |

**You will use:** ListView / DetailView, get_queryset() / get_context_data(), `slug + get_absolute_url()`, `Http404`, custom exceptions, `ModelForm`, `clean_<field>()`, try / except / else / finally, `messages`, `Post/Redirect/Get`, `logging`

> [!TIP]
> Keep this page open next to your editor. Every file is given in full or as an exact snippet: type it in, reading as you go. The numbers on this page come from the sample data.

## Before you start

*2 min*

Open your **mywallet** folder, activate the venv, and check that Part 1 still works.

**Windows · PowerShell or Command Prompt**

```bash
cd mywallet
.venv\Scripts\activate
python manage.py runserver
```

**macOS / Linux · Terminal**

```bash
cd mywallet
source .venv/bin/activate
python manage.py runserver
```

> [!WARNING]
> The home page should show your balance, contacts and recent activity from the database. If not, fix Part 1 first ([Lab 5 answers](../../module-5-django-foundations/lab-5/solution)) or start from [checkpoint-2](../../module-5-django-foundations/checkpoint-2). To get the same numbers as this page, load the sample data: **python manage.py loaddata sample_wallet** (Juan dela Cruz, 5 contacts, 7 transactions, balance ₱13,650.00).

## Part A · Checkpoint 3: History, receipts and contact pages

*about 35 min*

### Step 1: Give each row its own address: get_absolute_url()

Every contact and every transaction gets a page. `get_absolute_url()` returns that page's address, so templates and redirects never type URLs by hand. Add the import at the top of `wallet/models.py` and one method to each class:

**wallet/models.py · new import**

```python
from django.urls import reverse
```

**wallet/models.py · inside class Contact**

```python
    def get_absolute_url(self):
        return reverse("wallet:contact_detail", args=[self.slug])
```

**wallet/models.py · inside class Transaction**

```python
    def get_absolute_url(self):
        return reverse("wallet:transaction_detail", args=[self.pk])
```

> [!NOTE]
> `reverse()` builds the address from the URL **name** you add in Step 3. A contact uses its **slug** (maria-santos); a transaction uses its **pk** (8).

### Step 2: Write the three new views

Replace `wallet/views.py`. All three are **generic views**: you inherit (Module 3) and override only what you need.

**wallet/views.py**

```python
# wallet/views.py
from django.views.generic import DetailView, ListView, TemplateView

from .models import Contact, Transaction, Wallet


class DashboardView(TemplateView):
    template_name = "wallet/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["wallet"] = Wallet.get_main()
        context["recent"] = Transaction.recent()
        context["contacts"] = Contact.objects.all()
        return context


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


class TransactionDetailView(DetailView):
    model = Transaction
    template_name = "wallet/transaction_detail.html"
    context_object_name = "transaction"


class ContactDetailView(DetailView):
    model = Contact
    template_name = "wallet/contact_detail.html"
    context_object_name = "contact"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["transactions"] = self.object.transactions.all()
        return context
```

- `TransactionListView(ListView)` fetches every transaction, 10 per page. `get_queryset()` **overrides** the parent: `super()` gets all rows, then `?kind=IN` or `?kind=OUT` keeps one kind.
- `TransactionDetailView(DetailView)` finds one transaction by the `pk` in the address: the receipt.
- `ContactDetailView(DetailView)` finds one contact by `slug`, and `get_context_data()` adds the money you sent them.
- A pk or slug that doesn't exist raises **Http404**: Django catches it and shows a 404 page (Module 4).

### Step 3: Add the URLs

**wallet/urls.py**

```python
# wallet/urls.py
from django.urls import path

from . import views

app_name = "wallet"

urlpatterns = [
    path("", views.DashboardView.as_view(), name="dashboard"),
    path("history/", views.TransactionListView.as_view(), name="history"),
    path("history/<int:pk>/", views.TransactionDetailView.as_view(),
         name="transaction_detail"),
    path("contacts/<slug:slug>/", views.ContactDetailView.as_view(),
         name="contact_detail"),
]
```

> [!WARNING]
> The converter name must match the view: `<slug:slug>` and `<int:pk>`. `<slug:name>` gives **AttributeError: Generic detail view ContactDetailView must be called with either an object pk or a slug in the URLconf.**

### Step 4: Create the three templates

**wallet/templates/wallet/transaction_list.html**

```html
<!-- wallet/templates/wallet/transaction_list.html -->
{% extends "wallet/base.html" %}

{% block title %}History · PesoWallet{% endblock %}

{% block content %}
<section class="card">
  <h1>Transaction history</h1>
  <div class="tabs">
    <a href="?" class="{% if not kind %}active{% endif %}">All</a>
    <a href="?kind=IN"
       class="{% if kind == 'IN' %}active{% endif %}">Cash in</a>
    <a href="?kind=OUT"
       class="{% if kind == 'OUT' %}active{% endif %}">Sent</a>
  </div>
  <ul class="tx-list">
    {% for tx in transactions %}
      <li>
        <a href="{{ tx.get_absolute_url }}">
          {% if tx.is_cash_in %}
            <span class="tx-icon in">↓</span>
          {% else %}
            <span class="tx-icon out">↑</span>
          {% endif %}
          <span class="tx-main">
            <strong>{{ tx.title }}</strong>
            <small>{{ tx.created_at|date:"M j, Y · g:i A" }}
              {% if tx.note %} · {{ tx.note }}{% endif %}</small>
          </span>
          <span class="tx-amount {% if tx.is_cash_in %}in{% endif %}">
            {{ tx.display_amount }}
          </span>
        </a>
      </li>
    {% empty %}
      <li class="muted">Nothing here yet.</li>
    {% endfor %}
  </ul>
  {% if page_obj.has_other_pages %}
    <div class="pager">
      {% if page_obj.has_previous %}
        <a href="?kind={{ kind }}&page={{ page_obj.previous_page_number }}">
          ← Newer</a>
      {% endif %}
      <span>Page {{ page_obj.number }}
        of {{ page_obj.paginator.num_pages }}</span>
      {% if page_obj.has_next %}
        <a href="?kind={{ kind }}&page={{ page_obj.next_page_number }}">
          Older →</a>
      {% endif %}
    </div>
  {% endif %}
</section>
{% endblock %}
```

**wallet/templates/wallet/transaction_detail.html**

```html
<!-- wallet/templates/wallet/transaction_detail.html -->
{% extends "wallet/base.html" %}

{% block title %}Receipt · PesoWallet{% endblock %}

{% block content %}
<section class="card receipt">
  {% if transaction.is_cash_in %}
    <span class="tx-icon big in">↓</span>
  {% else %}
    <span class="tx-icon big out">↑</span>
  {% endif %}
  <h1>{{ transaction.title }}</h1>
  <p class="receipt-amount {% if transaction.is_cash_in %}in{% endif %}">
    {{ transaction.display_amount }}
  </p>
  <dl>
    <dt>Reference no.</dt>
    <dd>{{ transaction.reference }}</dd>
    <dt>Date</dt>
    <dd>{{ transaction.created_at|date:"F j, Y · g:i A" }}</dd>
    <dt>Type</dt>
    <dd>{{ transaction.get_kind_display }}</dd>
    {% if transaction.contact %}
      <dt>Recipient</dt>
      <dd>
        <a href="{{ transaction.contact.get_absolute_url }}">
          {{ transaction.contact }}</a> · {{ transaction.contact.mobile }}
      </dd>
    {% endif %}
    {% if transaction.note %}
      <dt>Note</dt>
      <dd>{{ transaction.note }}</dd>
    {% endif %}
  </dl>
  <a class="btn" href="{% url 'wallet:dashboard' %}">Back to home</a>
</section>
{% endblock %}
```

**wallet/templates/wallet/contact_detail.html**

```html
<!-- wallet/templates/wallet/contact_detail.html -->
{% extends "wallet/base.html" %}

{% block title %}{{ contact.name }} · PesoWallet{% endblock %}

{% block content %}
<section class="card profile">
  {% if contact.photo %}
    <img class="avatar big" src="{{ contact.photo.url }}"
         alt="{{ contact.name }}">
  {% else %}
    <span class="avatar big">{{ contact.initials }}</span>
  {% endif %}
  <h1>{{ contact.name }}</h1>
  <p class="muted">{{ contact.mobile }}</p>
</section>

<section class="card">
  <h2>Money sent to {{ contact.name }}</h2>
  <ul class="tx-list">
    {% for tx in transactions %}
      <li>
        <a href="{{ tx.get_absolute_url }}">
          <span class="tx-icon out">↑</span>
          <span class="tx-main">
            <strong>{{ tx.note|default:"No message" }}</strong>
            <small>{{ tx.created_at|date:"M j, Y · g:i A" }}</small>
          </span>
          <span class="tx-amount">
            {{ tx.display_amount }}
          </span>
        </a>
      </li>
    {% empty %}
      <li class="muted">
        You have not sent money to {{ contact.name }} yet.</li>
    {% endfor %}
  </ul>
</section>
{% endblock %}
```

> [!NOTE]
> `page_obj` comes from ListView's `paginate_by`. `get_kind_display` shows the label of a choices field: **Send money**, not OUT.

### Step 5: Link the pages from the home page and the menu

In `base.html`, add a History link after Home:

**wallet/templates/wallet/base.html · the nav**

```html
    <nav>
      <a href="{% url 'wallet:dashboard' %}">Home</a>
      <a href="{% url 'wallet:history' %}">History</a>
    </nav>
```

Replace `dashboard.html`: a History button, contacts and rows that are links, and a **See all** link.

**wallet/templates/wallet/dashboard.html**

```html
<!-- wallet/templates/wallet/dashboard.html -->
{% extends "wallet/base.html" %}

{% block content %}
<section class="balance-card">
  <p class="muted-light">Hello, {{ wallet.owner }}</p>
  <p class="label">Available balance</p>
  <p class="balance">₱{{ wallet.balance|floatformat:"2g" }}</p>
  <p class="muted-light">{{ wallet.mobile }}</p>
  <div class="actions">
    <a class="action" href="{% url 'wallet:history' %}">
      <span>☰</span>History</a>
  </div>
</section>

<section class="card">
  <h2>Send again</h2>
  <div class="contacts">
    {% for contact in contacts %}
      <a class="contact" href="{{ contact.get_absolute_url }}">
        {% if contact.photo %}
          <img class="avatar" src="{{ contact.photo.url }}"
               alt="{{ contact.name }}">
        {% else %}
          <span class="avatar">{{ contact.initials }}</span>
        {% endif %}
        <span>{{ contact.name }}</span>
      </a>
    {% empty %}
      <p class="muted">No contacts yet. Add one in the admin.</p>
    {% endfor %}
  </div>
</section>

<section class="card">
  <div class="card-head">
    <h2>Recent activity</h2>
    <a href="{% url 'wallet:history' %}">See all</a>
  </div>
  <ul class="tx-list">
    {% for tx in recent %}
      <li>
        <a href="{{ tx.get_absolute_url }}">
          {% if tx.is_cash_in %}
            <span class="tx-icon in">↓</span>
          {% else %}
            <span class="tx-icon out">↑</span>
          {% endif %}
          <span class="tx-main">
            <strong>{{ tx.title }}</strong>
            <small>{{ tx.created_at|date:"M j, Y · g:i A" }}</small>
          </span>
          <span class="tx-amount {% if tx.is_cash_in %}in{% endif %}">
            {{ tx.display_amount }}
          </span>
        </a>
      </li>
    {% empty %}
      <li class="muted">No transactions yet. Add one in the admin.</li>
    {% endfor %}
  </ul>
</section>
{% endblock %}
```

### Step 6: Click through it

Restart the server, then try each address:

| Address | You should see |
|---|---|
| `/history/` | All 7 transactions, newest first, with All / Cash in / Sent tabs |
| `/history/?kind=IN` | Only the 2 cash ins |
| `/history/3/` | The receipt for ₱1,200.00 sent to Paolo Reyes, reference PW-000003 |
| `/contacts/maria-santos/` | Maria's photo or initials, and the ₱500.00 you sent her |
| `/contacts/juan-luna/` | Page not found (404) · No contact found matching the query |

<img src="images/history.png" alt="✓ /history/" width="600">

*✓ /history/*

<img src="images/receipt.png" alt="✓ /history/3/" width="600">

*✓ /history/3/*

## Part B · Checkpoint 3: the wallet's rules

*about 15 min*

### Step 7: Bring back your Lab 4 exceptions

Create `wallet/exceptions.py`. `WalletError` and `InsufficientBalanceError` come straight from Lab 4, and `LimitExceededError` is the one from the Lab 4 challenge. `InvalidAmountError` isn't needed: the forms check amounts in Part C.

**wallet/exceptions.py**

```python
# wallet/exceptions.py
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

### Step 8: Teach Wallet its rules: LIMIT, top_up() and pay()

In `wallet/models.py`, add the imports at the top, then a class attribute and two methods inside `class Wallet`:

**wallet/models.py · top of the file**

```python
# wallet/models.py
from decimal import Decimal

from django.db import models
from django.urls import reverse

from .exceptions import InsufficientBalanceError, LimitExceededError
```

**wallet/models.py · class Wallet**

```python
class Wallet(TimeStampedModel):
    LIMIT = Decimal("100000.00")
```

**wallet/models.py · class Wallet, after get_main()**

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

- `LIMIT` is a **class attribute** (Module 2): one value for every wallet.
- Each method **raises first and changes later**: when a rule fails, the balance is not touched and nothing is saved.
- `InsufficientBalanceError(self.balance, amount)` passes both numbers, so the exception can work out `short_by`.

> [!TIP]
> Methods are not fields: `python manage.py makemigrations` still says **No changes detected**.

### Step 9: Test the rules in the shell

**Terminal · same on every system**

```bash
python manage.py shell
```

**▶ Type the lines after >>> (with the sample data)**

```text
>>> from decimal import Decimal
>>> from wallet.models import Wallet
>>> from wallet.exceptions import InsufficientBalanceError
>>> w = Wallet.get_main()
>>> w.balance
Decimal('13650.00')
>>> w.pay(Decimal("20000"))
Traceback (most recent call last):
  ...
wallet.exceptions.InsufficientBalanceError: Need ₱20,000.00, have ₱13,650.00.
>>> try:
...     w.pay(Decimal("20000"))
... except InsufficientBalanceError as e:
...     print(e, e.short_by)
...
Need ₱20,000.00, have ₱13,650.00. 6350.00
>>> w.top_up(Decimal("90000"))
Traceback (most recent call last):
  ...
wallet.exceptions.LimitExceededError: Wallet limit is ₱100,000.00.
>>> Wallet.get_main().balance
Decimal('13650.00')
```

The last line proves it: both failed calls left the balance at ₱13,650.00.

### Step 10: That's Checkpoint 3

<img src="images/lab6_c3_home.png" alt="✓ The home page with History and links" width="600">

*✓ The home page with History and links*

<img src="images/lab6_c3_contact.png" alt="✓ A contact page" width="600">

*✓ A contact page*

**✓ Checkpoint 3 check**

- [ ] /history/ lists every transaction, newest first, 10 per page
- [ ] The All / Cash in / Sent tabs filter the list
- [ ] Every row opens its receipt at /history/\<pk>/
- [ ] Every contact opens /contacts/\<slug>/ with a photo or initials
- [ ] A wrong slug or pk shows a 404 page
- [ ] exceptions.py, LIMIT, top_up() and pay() work in the shell

## Part C · Checkpoint 4: the Cash in form

*about 20 min*

### Step 11: Write CashInForm, a ModelForm

Create `wallet/forms.py`. A **ModelForm** reads your model and builds the inputs, checks the data, and saves the row. You only say which fields to use.

**wallet/forms.py · new file (first version)**

```python
# wallet/forms.py
from django import forms

from .models import Transaction


class CashInForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["amount", "note"]
        labels = {"note": "Source (optional)"}
```

### Step 12: Write the first Cash in view

Add the imports at the top of `wallet/views.py` and this function at the bottom:

**wallet/views.py · new imports**

```python
from django.shortcuts import redirect, render
...
from .forms import CashInForm
```

**wallet/views.py · add at the bottom**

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

- On **GET**, `request.POST or None` is None, so the form is empty. On **POST** it holds what was typed.
- `form.is_valid()` runs every check. Then `wallet.top_up()` adds the money (Part B).
- `form.instance.kind` sets the field that isn't in the form. `form.save()` creates the Transaction row.
- `redirect(saved)` calls the new row's `get_absolute_url()`: you land on its receipt.

### Step 13: Add the URL, the template and the menu link

**wallet/urls.py · add to urlpatterns**

```python
    path("cash-in/", views.cash_in, name="cash_in"),
```

**wallet/templates/wallet/cash_in.html**

```html
<!-- wallet/templates/wallet/cash_in.html -->
{% extends "wallet/base.html" %}

{% block title %}Cash in · PesoWallet{% endblock %}

{% block content %}
<section class="card form-card">
  <h1>Cash in</h1>
  <p class="muted">Add money to your wallet.</p>
  <p class="pill">Balance: ₱{{ wallet.balance|floatformat:"2g" }}</p>
  <form method="post" novalidate>
    {% csrf_token %}
    {% for field in form %}
      <div class="field{% if field.errors %} has-error{% endif %}">
        {{ field.label_tag }}
        {{ field }}
        {% for error in field.errors %}
          <p class="error">{{ error }}</p>
        {% endfor %}
      </div>
    {% endfor %}
    <button class="btn btn-block" type="submit">Cash in</button>
  </form>
</section>
{% endblock %}
```

**wallet/templates/wallet/base.html · add the Cash in link**

```html
    <nav>
      <a href="{% url 'wallet:dashboard' %}">Home</a>
      <a href="{% url 'wallet:history' %}">History</a>
      <a href="{% url 'wallet:cash_in' %}">Cash in</a>
    </nav>
```

> [!WARNING]
> Forgot `{% csrf_token %}`? Clicking the button gives **Forbidden (403) CSRF verification failed. Request aborted.** Add it inside the form and reload.

<img src="images/lab6_v1_cashin.png" alt="✓ GET /cash-in/" width="600">

*✓ GET /cash-in/*

<img src="images/lab6_v1_after.png" alt="✓ After a cash in of ₱1,000: the receipt" width="600">

*✓ After a cash in of ₱1,000: the receipt*

### Step 14: Add validation: clean_amount()

Replace `wallet/forms.py` with the final version. It adds a rule to CashInForm and the whole SendMoneyForm (Part D uses it).

**wallet/forms.py**

```python
# wallet/forms.py
from django import forms

from .models import Transaction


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

- `clean_<field>()` runs after Django's own checks. **Raise** `ValidationError` for bad input (Module 4); Django catches it and shows your message under the field.
- Good input: **return** the value. Forget the return and you get **This field cannot be null.**
- SendMoneyForm's `__init__` calls `super()` first (Module 3), then makes the contact required: in the model it may be empty (cash ins), in this form it may not.

**Terminal · same on every system**

```bash
python manage.py shell
```

**▶ Test both forms without a browser**

```text
>>> from wallet.forms import CashInForm, SendMoneyForm
>>> f = CashInForm({"amount": "50"})
>>> f.is_valid()
False
>>> f.errors["amount"]
['The smallest cash in is ₱100.']
>>> g = SendMoneyForm({"contact": 1, "amount": "650", "note": "  Merienda  "})
>>> g.is_valid()
True
>>> g.cleaned_data["contact"], g.cleaned_data["amount"], g.cleaned_data["note"]
(<Contact: Maria Santos>, Decimal('650'), 'Merienda')
```

<img src="images/add_errors.png" alt="✓ A cash in of ₱50 in the browser" width="600">

*✓ A cash in of ₱50 in the browser*

## Part D · Checkpoint 4: Send money, messages and PRG

*about 25 min*

### Step 15: Write the final views

Replace `wallet/views.py` with the final version. `cash_in()` now catches `LimitExceededError`, and the new `send_money()` catches `InsufficientBalanceError`.

**wallet/views.py**

```python
# wallet/views.py
import logging

from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.generic import DetailView, ListView, TemplateView

from .exceptions import InsufficientBalanceError, LimitExceededError
from .forms import CashInForm, SendMoneyForm
from .models import Contact, Transaction, Wallet

logger = logging.getLogger(__name__)


class DashboardView(TemplateView):
    template_name = "wallet/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["wallet"] = Wallet.get_main()
        context["recent"] = Transaction.recent()
        context["contacts"] = Contact.objects.all()
        return context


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


class TransactionDetailView(DetailView):
    model = Transaction
    template_name = "wallet/transaction_detail.html"
    context_object_name = "transaction"


class ContactDetailView(DetailView):
    model = Contact
    template_name = "wallet/contact_detail.html"
    context_object_name = "contact"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["transactions"] = self.object.transactions.all()
        return context


def cash_in(request):
    wallet = Wallet.get_main()
    form = CashInForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        amount = form.cleaned_data["amount"]
        try:
            wallet.top_up(amount)
        except LimitExceededError as e:
            form.add_error("amount", str(e))
        else:
            form.instance.kind = Transaction.Kind.CASH_IN
            saved = form.save()
            messages.success(request, f"Cash in of ₱{amount:,.2f} received.")
            return redirect(saved)
        finally:
            logger.info("Cash in attempt: ₱%s", amount)
    return render(request, "wallet/cash_in.html",
                  {"form": form, "wallet": wallet})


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

- **try**: the risky work, `wallet.pay(amount)`.
- **except InsufficientBalanceError as e**: `e` is the exception object. `str(e)` is its message and `e.short_by` its extra attribute. `form.add_error()` shows it under Amount, like a ValidationError.
- **else** runs only when nothing was raised: save, `messages.success()`, and `return redirect(saved)`.
- **finally** always runs: `logger.info()` writes every attempt to the terminal.
- `?to=maria-santos` in the address picks the contact in advance: the contact page's Send button uses it.

### Step 16: Add the URL, the template and the links

**wallet/urls.py**

```python
# wallet/urls.py
from django.urls import path

from . import views

app_name = "wallet"

urlpatterns = [
    path("", views.DashboardView.as_view(), name="dashboard"),
    path("history/", views.TransactionListView.as_view(), name="history"),
    path("history/<int:pk>/", views.TransactionDetailView.as_view(),
         name="transaction_detail"),
    path("contacts/<slug:slug>/", views.ContactDetailView.as_view(),
         name="contact_detail"),
    path("cash-in/", views.cash_in, name="cash_in"),
    path("send/", views.send_money, name="send_money"),
]
```

**wallet/templates/wallet/send_money.html**

```html
<!-- wallet/templates/wallet/send_money.html -->
{% extends "wallet/base.html" %}

{% block title %}Send money · PesoWallet{% endblock %}

{% block content %}
<section class="card form-card">
  <h1>Send money</h1>
  <p class="muted">Send money to one of your contacts.</p>
  <p class="pill">Balance: ₱{{ wallet.balance|floatformat:"2g" }}</p>
  <form method="post" novalidate>
    {% csrf_token %}
    {% for field in form %}
      <div class="field{% if field.errors %} has-error{% endif %}">
        {{ field.label_tag }}
        {{ field }}
        {% for error in field.errors %}
          <p class="error">{{ error }}</p>
        {% endfor %}
      </div>
    {% endfor %}
    <button class="btn btn-block" type="submit">Send now</button>
  </form>
</section>
{% endblock %}
```

**wallet/templates/wallet/base.html · the final nav**

```html
    <nav>
      <a href="{% url 'wallet:dashboard' %}">Home</a>
      <a href="{% url 'wallet:history' %}">History</a>
      <a href="{% url 'wallet:cash_in' %}">Cash in</a>
      <a class="btn btn-small"
         href="{% url 'wallet:send_money' %}">Send</a>
    </nav>
```

**wallet/templates/wallet/dashboard.html · the three action buttons**

```html
  <div class="actions">
    <a class="action" href="{% url 'wallet:cash_in' %}">
      <span>＋</span>Cash in</a>
    <a class="action" href="{% url 'wallet:send_money' %}">
      <span>➜</span>Send money</a>
    <a class="action" href="{% url 'wallet:history' %}">
      <span>☰</span>History</a>
  </div>
```

**wallet/templates/wallet/contact_detail.html · inside the profile card, after the mobile number**

```html
  <a class="btn"
     href="{% url 'wallet:send_money' %}?to={{ contact.slug }}">
    Send money to {{ contact.name }}</a>
```

> [!TIP]
> The green message needs the `{% for message in messages %}` loop in base.html. You added it in Lab 5; check it is still inside `<main>`.

### Step 17: Turn on logging

Add this at the bottom of `wallet_site/settings.py` so `logger.info()` prints in the server terminal:

**wallet_site/settings.py · add at the bottom**

```python
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "loggers": {"wallet": {"handlers": ["console"], "level": "INFO"}},
}
```

### Step 18: Try it: that's Checkpoint 4

1. Send **₱20,000** to Ana Cruz: the form comes back with the red error; nothing is saved.
2. Send **₱650** to Maria Santos with the message Merienda: you land on the receipt with a green note.
3. Refresh the receipt: the green note is gone (it shows once), and no second payment is made (PRG).

<img src="images/send_short.png" alt="✓ Not enough balance" width="600">

*✓ Not enough balance*

<img src="images/add_success.png" alt="✓ After sending ₱650" width="600">

*✓ After sending ₱650*

**▶ Server terminal (logger lines and what happened)**

```text
Send attempt: ₱20000 to Ana Cruz
POST /send/ 200  → form shown again with the error
Send attempt: ₱650 to Maria Santos
POST /send/ 302  → redirect to /history/8/
POST /cash-in/ 200  → ₱50: invalid form, so no attempt is logged
```

<img src="images/list_m3.png" alt="✓ Checkpoint 4: the finished home page" width="600">

*✓ Checkpoint 4: the finished home page*

**✓ Done when**

- [ ] Every history row opens its receipt; every contact opens their page; a wrong slug is 404
- [ ] A cash in of ₱50 shows The smallest cash in is ₱100.; nothing saved
- [ ] A send bigger than the balance shows Need …, have … Short by …; nothing saved
- [ ] A good send shows the green message once and the new balance
- [ ] The server terminal logs every send and cash in attempt
- [ ] python manage.py check shows no issues

## Challenge (optional)

*10 min*

Add a `@property room_left` to Wallet that returns how much more money fits under the limit. Show it on the Cash in page under the balance: **You can still add ₱86,350.00.** Do you need a migration?

## Think about it

**1.** Why does `send_money()` call `redirect(saved)` after saving instead of `render()`?

**2.** `wallet.pay()` raises before it changes the balance. What would go wrong if it subtracted first and raised after?

**3.** Where does the text **Short by ₱6,350.00** come from? Name the file, the class and the attribute.

## Check your answers

Try every step yourself first. Then open **[the answers, explained](solution)**. For each part you will see the code, how it works, and why it is written that way.

## Common errors in this lab

| Error (or what you see) | Usual cause | Fix |
|---|---|---|
| `Nothing here yet. (but the admin has rows)` | ListView without context_object_name | `context_object_name = "transactions"` |
| `NoReverseMatch: Reverse for 'contact_detail' with no arguments not found.` | reverse() without args | `args=[self.slug]` |
| `AttributeError: Generic detail view ContactDetailView must be called with either an object pk or a slug in the URLconf.` | `<slug:name>` in urls.py | `<slug:slug>` |
| `Page not found (404) · No contact found matching the query` | The slug doesn't exist (correct!) | Check the slug in the admin |
| `ImportError: cannot import name 'InsufficientBalanceError' from 'wallet.exceptions'` | exceptions.py missing or a typo | Create it (Step 7); check the spelling |
| `Forbidden (403) CSRF verification failed. Request aborted.` | No `{% csrf_token %}` | Add it inside the form, reload |
| `ImproperlyConfigured: Creating a ModelForm without either the 'fields' attribute or the 'exclude' attribute is prohibited` | Meta has no fields | List the fields |
| `This field cannot be null. (on a filled-in field)` | clean_amount() without return | return amount |
| `AttributeError: 'SendMoneyForm' object has no attribute 'cleaned_data'` | cleaned_data before is_valid() | Call form.is_valid() first |
| The green message never shows | No messages loop in base.html | Add the loop inside \<main> |
| Money sent twice after a refresh | render() after saving | `return redirect(saved)` |

> [!TIP]
> Still stuck? The Module 6 deck has an **Error lookup** slide and a Common mistake slide for each error above.
