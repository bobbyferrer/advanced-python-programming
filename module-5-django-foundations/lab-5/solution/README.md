# Lab 5 answers, explained

This page has the answer to every step of [Lab 5](../README.md), how it works, and why it is written that way. Try the lab first.

The Lab 5 exercise gives you every file, so there is no hidden code here. This page explains **how each part works and why it is built that way**. The finished code is in [checkpoint-1](../../checkpoint-1) (end of Part B) and [checkpoint-2](../../checkpoint-2) (end of Part D).

## Part A: Project setup (Steps 1 to 6)

**How it works**

1. The **virtual environment** is a folder (`.venv`) with its own Python packages. While it is active, `pip install` puts packages there and not in your whole computer.
2. `requirements.txt` lists the exact versions you installed, so another person can install the same ones with `pip install -r requirements.txt`.
3. `startproject wallet_site .` makes the **project**: the settings and the main URL list. The dot puts `manage.py` in the current folder.
4. `startapp wallet` makes the **app**: the folder for your own models, views and templates.
5. `local_key.py` holds your **secret key**. `settings.py` imports it, so Django works as before. `.gitignore` tells Git to skip that file.

**Why it is done this way**

- Two projects may need different Django versions. Separate environments keep them from breaking each other.
- Django only looks for models, templates and static files in apps listed in `INSTALLED_APPS`. That is why you must add `"wallet"`.
- `TIME_ZONE = "Asia/Manila"` makes dates show in Philippine time. With UTC, something you save at 7 AM in Manila would show yesterday's date.
- Django uses the secret key to protect logins. Anyone can read a public repository, so the key must stay on your computer. The finished code in this course keeps a practice key in `settings.py`, so that you can run it right away. Never do that with a real site.

## Part B: The home page from a template (Steps 7 to 11)

### URLs

```python
app_name = "wallet"

urlpatterns = [
    path("", views.DashboardView.as_view(), name="dashboard"),
]
```

**How it works**

1. The browser asks for `/`. Django reads `wallet_site/urls.py`, which passes the address on with `include("wallet.urls")`.
2. `wallet/urls.py` matches the empty path `""` and runs `DashboardView`.

**Why it is written this way**

- The app keeps its own URL list, so the project's file stays short.
- `app_name` and `name="dashboard"` let templates write `{% url 'wallet:dashboard' %}`. If the address changes later, the links still work.
- `.as_view()` is needed because `path()` wants a function, and `DashboardView` is a class.

### The view

```python
class DashboardView(TemplateView):
    template_name = "wallet/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["wallet"] = {"owner": "Juan dela Cruz",
                             "balance": 13650}
        context["recent"] = [
            {"title": "Sent to Grace Lim", "amount": 1500},
            {"title": "Cash in", "amount": 3000},
            {"title": "Sent to Ana Cruz", "amount": 350},
        ]
        return context
```

**How it works**

1. `DashboardView` inherits from `TemplateView`, which already knows how to load a template and send it to the browser.
2. You override one method, `get_context_data()`. `super()` returns the parent's dictionary, and you add your own data to it.
3. Each key becomes a name in the template: `context["wallet"]` is `{{ wallet }}`.

**Why it is written this way**

- This is Module 3 in real use: inherit the parent, override one method, call `super()`.
- Calling `super()` first keeps what Django puts in the context. If you start from an empty dictionary, you lose it.
- The sample data is typed in on purpose. You can check that the page works before you add a database. In Part D only the data changes.

### The templates

**How it works**

1. `base.html` holds what every page shares: the header, the footer and the CSS link. It marks empty places with `{% block title %}` and `{% block content %}`.
2. `dashboard.html` starts with `{% extends "wallet/base.html" %}` and fills those blocks.
3. `{% for tx in recent %}` repeats its content for each item. `{% empty %}` shows only when the list has nothing in it.

**Why it is written this way**

- Template inheritance works like class inheritance: the child replaces only what is different. To change the menu, you edit one file and every page follows.
- The folder is `wallet/templates/wallet/`, with the app name twice. Django puts the templates of all apps together, so the second `wallet` stops your `dashboard.html` from mixing with another app's file of the same name.
- `{% load static %}` must come before `{% static %}`, because the tag does not exist until it is loaded.

## Part C: Models, migrations and photos (Steps 12 to 15)

### TimeStampedModel

```python
class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
```

**How it works**

1. `auto_now_add=True` saves the time when a row is created. `auto_now=True` saves the time again on every save.
2. `abstract = True` means "share my fields, but don't make a table for me".
3. `Wallet`, `Contact` and `Transaction` inherit from it, so all three have both fields.

**Why it is written this way**

- You write the two fields once, not three times.
- Without `abstract = True`, Django makes a real table for it and links every child to that table. Here that also stops `makemigrations` with error `models.E006`.

### Wallet and Contact

```python
class Wallet(TimeStampedModel):
    owner = models.CharField(max_length=100)
    mobile = models.CharField(max_length=11)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.owner} (₱{self.balance:,.2f})"

    @classmethod
    def get_main(cls):
        wallet, created = cls.objects.get_or_create(
            pk=1, defaults={"owner": "Juan dela Cruz", "mobile": "09171234567"})
        return wallet
```

```python
    @property
    def initials(self):
        words = self.name.split()[:2]
        return "".join(word[0] for word in words).upper()
```

**How it works**

1. `get_main()` asks for wallet number 1. If it does not exist yet, `get_or_create()` makes it with the `defaults`.
2. `initials` takes the first letter of the first two words: Maria Santos gives MS.

**Why it is written this way**

- `get_main()` is a class method because you call it **before** you have a wallet object. Every view that needs the wallet uses this one line.
- `initials` is a property, not a field. It can always be worked out from the name, so saving it would only give you two values that can disagree.
- Money uses `DecimalField`, not `FloatField`. Floats make tiny rounding errors (`0.1 + 0.2` is not exactly `0.3`), and that is not acceptable for a balance.
- `slug` is `unique=True` because it becomes part of the page address in Lab 6. Two contacts can't share one address.

### Transaction

```python
class Transaction(TimeStampedModel):
    class Kind(models.TextChoices):
        CASH_IN = "IN", "Cash in"
        SEND = "OUT", "Send money"

    kind = models.CharField(max_length=3, choices=Kind.choices)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    contact = models.ForeignKey(Contact, on_delete=models.PROTECT, null=True,
                                blank=True, related_name="transactions")
    note = models.CharField(max_length=100, blank=True)
```

```python
    @property
    def is_cash_in(self):
        return self.kind == Transaction.Kind.CASH_IN

    @property
    def title(self):
        if self.is_cash_in:
            return "Cash in"
        return f"Sent to {self.contact}"

    @property
    def display_amount(self):
        sign = "+" if self.is_cash_in else "-"
        return f"{sign}₱{self.amount:,.2f}"
```

**How it works**

1. `TextChoices` pairs a short value for the database (`OUT`) with a label for people (`Send money`).
2. `ForeignKey(Contact)` links each transaction to one contact. One contact can have many transactions.
3. `display_amount` checks the kind and puts `+` or `-` in front.

**Why it is written this way**

- The amount is always positive and the kind decides the sign. If you allowed both, a row could say "Cash in" and "-500", and no one would know which is right.
- `null=True, blank=True` lets a cash in have no contact. `null` is about the database, `blank` is about forms.
- `on_delete=models.PROTECT` stops you from deleting a contact who still has transactions, so your history never loses a name.
- `Contact` is written above `Transaction` because Python must know the name before you use it.

### Migrations and media

**How it works**

1. `makemigrations` compares your models with the last migration and writes the difference in a file. `migrate` runs that file on the database.
2. An uploaded photo is saved in `media/contacts/`. The database keeps only its path.
3. `static(settings.MEDIA_URL, ...)` lets the development server send those photos to the browser.

**Why there are two commands**

- You can read the plan before it changes the database, and other people can run the same plan on their own copy.
- Static files are part of your code (CSS). Media files come from users (photos). They are kept apart, so your code folder does not fill up with uploads.

## Part D: The admin and real data (Steps 16 to 19)

```python
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ["name", "mobile"]
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name", "mobile"]
```

**How it works**

1. `@admin.register(Contact)` connects the model to the admin. It is a decorator, like the ones in Module 2.
2. `ContactAdmin` inherits all the add, edit and delete pages. You only set a few class attributes.
3. `prepopulated_fields` fills in the slug while you type the name.

```python
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["wallet"] = Wallet.get_main()
        context["recent"] = Transaction.recent()
        context["contacts"] = Contact.objects.all()
        return context
```

**Why the change from sample data to the database is so small**

- The template only asks for `wallet`, `recent` and `contacts`. It does not care where they come from, so the view swaps typed-in data for `Wallet.get_main()`, `Transaction.recent()` and `Contact.objects.all()`.
- The questions to the database live in the models (`get_main()`, `recent()`). The view stays short, and other views can reuse them.
- `select_related("contact")` inside `recent()` fetches the contacts in the same query. Without it, Django would ask the database again for every row on the page.

## Challenge: first names and a count

Files that change: [models.py](../../lab-5-challenge-solution/wallet/models.py) and [dashboard.html](../../lab-5-challenge-solution/wallet/templates/wallet/dashboard.html)

```python
    @property
    def first_name(self):
        return self.name.split()[0]
```

```html
<h2>Send again · {{ contacts|length }} contacts</h2>
...
<span>{{ contact.first_name }}</span>
```

**How it works**

1. `self.name.split()` cuts the name at the spaces, and `[0]` takes the first word: Maria Santos gives Maria.
2. `contacts|length` counts the contacts the view sent: 5 with the sample data.

**Why no migration is needed**

- Migrations follow **fields**, which are columns in the database. A property is Python code that runs when you read it, and a template only shows data. No column changed, so `makemigrations` says `No changes detected`.
- The template reads `{{ contact.first_name }}` with no `()`, the same way it reads a field.

## Think about it: answers

**1. Why didn't `makemigrations` create a table for TimeStampedModel?**

Its `Meta` says `abstract = True`. An abstract model only shares its fields with child models. Only Wallet, Contact and Transaction get tables, and all three have created_at and updated_at as columns.

**2. You added `@property initials` to Contact. Does that need a new migration? Why or why not?**

No. Migrations only follow **fields** (database columns). A property is plain Python code that runs when you read it, so nothing in the database changes. Check: `python manage.py makemigrations` says **No changes detected**.

**3. Amounts are saved without a minus sign. How does your page know that ₱500 to Maria Santos is money going **out**?**

Through the **kind** field: it is `OUT` (Send money). `is_cash_in` checks the kind, and `display_amount` puts + or − in front. The template uses `tx.is_cash_in` to pick the green or red style.
