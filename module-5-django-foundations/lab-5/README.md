# Lab 5: Build PesoWallet Part 1: Checkpoints 1 and 2

**Goal:** Create the wallet_site project and wallet app and show a styled home page from templates (Checkpoint 1). Then store your wallet, contacts and transactions in the database, with contact photos, manage them in the Django admin, and show them on the home page (Checkpoint 2).

| Module | Time | You need |
|---|---|---|
| 5 · Django Foundations | about 88 minutes (Checkpoint 1 ≈ 43, Checkpoint 2 ≈ 45) | Python 3.12/3.13, internet once (pip), 1–3 photos for your contacts (PNG or JPG, optional) |

**You will use:** `venv`, startproject / startapp, `path() + include()`, `TemplateView`, template inheritance, static files, models + migrations, abstract base model, `TextChoices`, `ForeignKey`, ImageField + Pillow, `admin`, `fixtures`

> [!TIP]
> Keep this page open next to your editor. Every Python and template file below is complete: type it in (reading as you type is how you learn). Use your own name, or Juan's sample data.

## Part A · Project setup

*about 23 min*

### Step 1: Make the project folder and the virtual environment

A **virtual environment** (venv) is a private box of packages for this one project. Everything you install today goes inside it.

**Windows · PowerShell or Command Prompt**

```bash
mkdir mywallet
cd mywallet
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux · Terminal**

```bash
mkdir mywallet
cd mywallet
python3 -m venv .venv
source .venv/bin/activate
```

**✓ Your prompt now starts with (.venv)**

```text
(.venv) PS C:\mywallet>          ← Windows
(.venv) juan@laptop mywallet %   ← macOS / Linux
```

> [!WARNING]
> PowerShell says **running scripts is disabled on this system**? Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once (answer Y), then activate again. Or use Command Prompt: `.venv\Scripts\activate.bat`.

> [!TIP]
> From here on, with (.venv) on, type `python` on every system, even macOS. Every new terminal needs the activate command again.

### Step 2: Install Django 5.2 and save requirements.txt

**Terminal · same on every system**

```bash
pip install "django==5.2.*"
python -m django --version
pip freeze > requirements.txt
```

**✓ Last lines you should see (versions may be newer)**

```text
Successfully installed asgiref-3.13.0 django-5.2.20 sqlparse-0.6.1
5.2.20
```

### Step 3: Create the project: wallet_site

**Terminal · same on every system**

```bash
django-admin startproject wallet_site .
```

No output means it worked. **Don't forget the space and the dot** at the end: it puts manage.py right here.

**Folder tree**

```text
mywallet/
├── .venv/
├── manage.py              # runs every Django command
├── requirements.txt
└── wallet_site/           # project settings package
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    └── wsgi.py
```

### Step 4: Run the development server once

**Terminal · same on every system**

```bash
python manage.py runserver
```

**✓ You should see (main lines)**

```text
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).

You have 18 unapplied migration(s). Your project may not work properly until you apply the migrations for app(s): admin, auth, contenttypes, sessions.
Run 'python manage.py migrate' to apply them.
December 16, 2026 - 09:47:14
Django version 5.2.20, using settings 'wallet_site.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

Open **http://127.0.0.1:8000/**. The rocket page means Django works. The red note about 18 unapplied migrations is normal for now: Part C fixes it. Stop the server with **Ctrl+C**.

<img src="images/rocket.png" alt="The default Django page" width="600">

*The default Django page*

> [!TIP]
> Tip: keep **two terminals** open, both in mywallet with (.venv) on. Terminal 1 runs the server; terminal 2 runs commands like migrate.

### Step 5: Create the wallet app, register it, and set the time zone

**Terminal · same on every system**

```bash
python manage.py startapp wallet
```

Open `wallet_site/settings.py`. Add the app to `INSTALLED_APPS` (keep the comma), then find `TIME_ZONE` further down and change it to Manila.

**wallet_site/settings.py · INSTALLED_APPS**

```python
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "wallet",             # add this line
]
```

**wallet_site/settings.py · further down**

```python
TIME_ZONE = "Asia/Manila"     # was "UTC"
```

> [!NOTE]
> With UTC, a cash in at 7 AM in Manila would be saved with yesterday's date. The time zone makes every date and time on your receipts Philippine time.

### Step 6: Move the secret key into its own file

Django made a **secret key** for your project. It protects logins, so it must never reach GitHub. Create the new file `wallet_site/local_key.py`. Then open `wallet_site/settings.py`, **cut** the line that starts with `SECRET_KEY =`, and paste it into the new file. Your own key looks different from this one:

**wallet_site/local_key.py · new file**

```python
SECRET_KEY = 'django-insecure-…your own long key…'
```

In `settings.py`, type this line in the place where the key was:

**wallet_site/settings.py · in place of the old line**

```python
from .local_key import SECRET_KEY
```

In the `mywallet` folder, next to `manage.py`, create a file named `.gitignore`. The name starts with a dot. It lists what Git must **not** upload:

**mywallet/.gitignore · new file**

```text
.venv/
__pycache__/
db.sqlite3
media/
local_key.py
```

**Terminal · same on every system**

```bash
python manage.py check
```

**✓ You should see**

```text
System check identified no issues (0 silenced).
```

> [!WARNING]
> See `ModuleNotFoundError: No module named 'wallet_site.local_key'`? The file has another name or is in the wrong folder. It belongs beside `settings.py`. Keep it in your zip when you submit, because PesoWallet does not start without it. The course code on GitHub keeps a practice key in settings.py, so that you can run it right away.

## Part B · Checkpoint 1: a home page from a template

*about 20 min*

### Step 7: Connect the URLs

The project's `urls.py` sends every address to the app's own `urls.py`. Create `wallet/urls.py` yourself: startapp does not make it.

**wallet_site/urls.py**

```python
# wallet_site/urls.py
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("wallet.urls")),
]
```

**wallet/urls.py · new file**

```python
from django.urls import path

from . import views

app_name = "wallet"

urlpatterns = [
    path("", views.DashboardView.as_view(), name="dashboard"),
]
```

### Step 8: Write DashboardView with sample data

`DashboardView` **inherits** from Django's `TemplateView` (Module 3). You **override** `get_context_data()`: call `super()` first, then add your own data. For now the wallet and the recent transactions are plain dicts and lists. Part D swaps them for the database.

**wallet/views.py**

```python
from django.views.generic import TemplateView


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

### Step 9: Create the templates: base.html and dashboard.html

Templates live in a folder **inside the app**, with the app's name repeated. The path matters:

**Folder tree**

```text
wallet/
└── templates/
    └── wallet/
        ├── base.html
        └── dashboard.html
```

**wallet/templates/wallet/base.html**

```html
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport"
        content="width=device-width, initial-scale=1">
  <title>{% block title %}PesoWallet{% endblock %}</title>
  <link rel="stylesheet"
        href="{% static 'wallet/css/style.css' %}">
</head>
<body>
  <header class="topbar">
    <a class="brand" href="{% url 'wallet:dashboard' %}">
      <span class="logo">₱</span> PesoWallet
    </a>
    <nav>
      <a href="{% url 'wallet:dashboard' %}">Home</a>
    </nav>
  </header>

  <main class="page">
    {% for message in messages %}
      <div class="alert alert-{{ message.tags }}">{{ message }}</div>
    {% endfor %}
    {% block content %}{% endblock %}
  </main>

  <footer class="footer">PesoWallet · a practice app · no real money</footer>
</body>
</html>
```

**wallet/templates/wallet/dashboard.html**

```html
{% extends "wallet/base.html" %}

{% block title %}Home · PesoWallet{% endblock %}

{% block content %}
<section class="balance-card">
  <p>Hello, {{ wallet.owner }}</p>
  <p class="balance">₱{{ wallet.balance }}</p>
</section>
<section class="card">
  <h2>Recent activity</h2>
  {% for tx in recent %}
    <p class="tx-row">{{ tx.title }} · ₱{{ tx.amount }}</p>
  {% empty %}
    <p>No transactions yet.</p>
  {% endfor %}
</section>
{% endblock %}
```

> [!NOTE]
> **Template inheritance** works like class inheritance: `dashboard.html` **extends** the parent and **overrides** only the `title` and `content` blocks. `{% extends %}` must be the first tag.

### Step 10: Add the CSS file

**Folder tree**

```text
wallet/
└── static/
    └── wallet/
        └── css/
            └── style.css
```

Typing CSS is not the goal of this lab. Copy [style.css](../checkpoint-1/wallet/static/wallet/css/style.css) from `checkpoint-1`.

> [!TIP]
> Change the colors at the top of style.css to make the wallet yours.

### Step 11: Run it: that's Checkpoint 1

Restart the server (Ctrl+C, then run it again) so Django finds the new template and static folders. Open **http://127.0.0.1:8000/**.

**Terminal · same on every system**

```bash
python manage.py runserver
```

<img src="images/m1.png" alt="✓ Checkpoint 1: your page, styled, with sample data" width="600">

*✓ Checkpoint 1: your page, styled, with sample data*

**✓ Checkpoint 1 check**

- [ ] venv on, Django 5.2 installed, requirements.txt saved
- [ ] wallet_site project and wallet app created
- [ ] SECRET_KEY is in `wallet_site/local_key.py`, and .gitignore lists that file
- [ ] `"wallet"` in INSTALLED_APPS and `TIME_ZONE = "Asia/Manila"`
- [ ] wallet/urls.py included in wallet_site/urls.py
- [ ] base.html with title and content blocks, and the CSS
- [ ] dashboard.html extends base.html
- [ ] DashboardView(TemplateView) sends the sample wallet and transactions

## Part C · Checkpoint 2: models, migrations and photos

*about 25 min*

### Step 12: Install Pillow

`ImageField` needs the **Pillow** library to read images. Install it in the venv and update requirements.txt.

**Terminal · same on every system**

```bash
pip install Pillow
pip freeze > requirements.txt
```

**✓ Last line (version may be newer)**

```text
Successfully installed pillow-13.0.0
```

### Step 13: Write the models: TimeStampedModel, Wallet, Contact and Transaction

Replace everything in `wallet/models.py`. `TimeStampedModel` is an **abstract base model**: it has no table of its own. The other three **inherit** its `created_at` and `updated_at` fields (Module 3). `@property` and `@classmethod` are the decorators from Module 2.

**wallet/models.py**

```python
# wallet/models.py
from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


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


class Contact(TimeStampedModel):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    mobile = models.CharField(max_length=11)
    photo = models.ImageField(upload_to="contacts/", blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    @property
    def initials(self):
        words = self.name.split()[:2]
        return "".join(word[0] for word in words).upper()


class Transaction(TimeStampedModel):
    class Kind(models.TextChoices):
        CASH_IN = "IN", "Cash in"
        SEND = "OUT", "Send money"

    kind = models.CharField(max_length=3, choices=Kind.choices)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    contact = models.ForeignKey(Contact, on_delete=models.PROTECT, null=True,
                                blank=True, related_name="transactions")
    note = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.display_amount} {self.title}"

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

    @property
    def reference(self):
        return f"PW-{self.pk:06d}"

    @classmethod
    def recent(cls, count=5):
        return cls.objects.select_related("contact")[:count]
```

- `abstract = True` means “share my fields, but don't make a table for me”.
- `Wallet.get_main()` is a **class method**: it returns wallet number 1, and creates it the first time.
- `initials` is a **property**: Maria Santos → MS, shown when a contact has no photo.
- `Kind(models.TextChoices)` lists the allowed kinds: `IN` shows as Cash in, `OUT` as Send money. The admin shows a dropdown.
- `ForeignKey`: a sent transaction belongs to one contact. A cash in has none, so it may be empty (`null=True, blank=True`). `PROTECT` stops you from deleting a contact who still has transactions.
- Amounts are always positive. The kind decides the sign: that's what `display_amount` checks.

### Step 14: Make and apply the migration

A **migration** is a file that tells the database how to change. Run both commands in terminal 2:

**Terminal · same on every system**

```bash
python manage.py makemigrations
```

**✓ You should see**

```text
Migrations for 'wallet':
  wallet/migrations/0001_initial.py
    + Create model Contact
    + Create model Wallet
    + Create model Transaction
```

**Terminal · same on every system**

```bash
python manage.py migrate
```

**✓ You should see (19 OKs)**

```text
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions, wallet
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying admin.0001_initial... OK
  Applying admin.0002_logentry_remove_auto_add... OK
  Applying admin.0003_logentry_add_action_flag_choices... OK
  Applying contenttypes.0002_remove_content_type_name... OK
  Applying auth.0002_alter_permission_name_max_length... OK
  Applying auth.0003_alter_user_email_max_length... OK
  Applying auth.0004_alter_user_username_opts... OK
  Applying auth.0005_alter_user_last_login_null... OK
  Applying auth.0006_require_contenttypes_0002... OK
  Applying auth.0007_alter_validators_add_error_messages... OK
  Applying auth.0008_alter_user_username_max_length... OK
  Applying auth.0009_alter_user_last_name_max_length... OK
  Applying auth.0010_alter_group_name_max_length... OK
  Applying auth.0011_update_proxy_permissions... OK
  Applying auth.0012_alter_user_first_name_max_length... OK
  Applying sessions.0001_initial... OK
  Applying wallet.0001_initial... OK
```

> [!WARNING]
> makemigrations stops with `(models.E006) The field 'contact' clashes with the field 'contact' from model 'wallet.timestampedmodel'.`? You forgot `abstract = True`. Add the Meta class and run makemigrations again.

### Step 15: Tell Django where uploaded photos go

Add these lines at the bottom of `wallet_site/settings.py`:

**wallet_site/settings.py · add at the bottom**

```python
# Uploaded files (contact photos from the admin)
MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"
```

Then serve those files while you develop. Replace `wallet_site/urls.py` with:

**wallet_site/urls.py**

```python
# wallet_site/urls.py
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("wallet.urls")),
]

# Serve uploaded files while DEBUG = True (development only)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

> [!NOTE]
> `static()` only serves media while `DEBUG = True` on your own computer. That is all this course needs.

## Part D · Checkpoint 2: the admin and real data

*about 20 min*

### Step 16: Create a superuser (your admin login)

**Terminal · same on every system**

```bash
python manage.py createsuperuser
```

**✓ Example (type your own answers)**

```text
Username (leave blank to use 'pcuser'): juan
Email address: juan@example.com
Password: 
Password (again): 
Superuser created successfully.
```

> [!TIP]
> The password stays invisible while you type. That is normal. Remember it: you need it in the next step.

### Step 17: Register the three models in the admin

**wallet/admin.py**

```python
# wallet/admin.py
from django.contrib import admin

from .models import Contact, Transaction, Wallet


@admin.register(Wallet)
class WalletAdmin(admin.ModelAdmin):
    list_display = ["owner", "mobile", "balance"]


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ["name", "mobile"]
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name", "mobile"]


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ["created_at", "kind", "amount", "contact", "note"]
    list_filter = ["kind"]
```

- `@admin.register(...)` is a decorator (Module 2) that connects a model to the admin.
- Each admin class inherits from `admin.ModelAdmin` and only changes a few settings (Module 3).
- `prepopulated_fields` fills the slug from the name as you type: Maria Santos → maria-santos.

### Step 18: Add your data: by hand, or load the sample

Start the server, open **http://127.0.0.1:8000/admin/** and log in. Then pick **one** way:

1. **By hand:** Wallets → Add (your name, mobile, a starting balance). Contacts → Add **3 or more**, and **Choose File** for at least one photo. Transactions → Add **5 or more**: kind, amount **without a minus sign**, contact (empty for a cash in) and a note.
2. **Load the sample:** copy [sample_wallet.json](../checkpoint-2/wallet/fixtures/sample_wallet.json) into `wallet/fixtures/` in your project, then run the command below. You get Juan's wallet, 5 contacts and 7 transactions. Add photos to 1–3 contacts in the admin.

**Terminal · same on every system**

```bash
python manage.py loaddata sample_wallet
```

**✓ You should see**

```text
Installed 13 object(s) from 1 fixture(s)
```

<img src="images/admin_add_crop.png" alt="Adding a contact with a photo" width="600">

*Adding a contact with a photo*

<img src="images/admin_cl_crop.png" alt="✓ The transactions list in the admin" width="600">

*✓ The transactions list in the admin*

> [!TIP]
> Check your project folder: a new `media/contacts/` folder now holds the photo. The database only keeps its path.

### Step 19: Show the database data on your page: that's Checkpoint 2

Change the view: the wallet, the newest transactions and the contacts now come from the database, through your class methods.

**wallet/views.py**

```python
# wallet/views.py
from django.views.generic import TemplateView

from .models import Contact, Transaction, Wallet


class DashboardView(TemplateView):
    template_name = "wallet/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["wallet"] = Wallet.get_main()
        context["recent"] = Transaction.recent()
        context["contacts"] = Contact.objects.all()
        return context
```

Then replace dashboard.html: the balance card, the contacts with photo or initials, and the recent activity with signed amounts.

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
</section>

<section class="card">
  <h2>Send again</h2>
  <div class="contacts">
    {% for contact in contacts %}
      <div class="contact">
        {% if contact.photo %}
          <img class="avatar" src="{{ contact.photo.url }}"
               alt="{{ contact.name }}">
        {% else %}
          <span class="avatar">{{ contact.initials }}</span>
        {% endif %}
        <span>{{ contact.name }}</span>
      </div>
    {% empty %}
      <p class="muted">No contacts yet. Add one in the admin.</p>
    {% endfor %}
  </div>
</section>

<section class="card">
  <h2>Recent activity</h2>
  <ul class="tx-list">
    {% for tx in recent %}
      <li>
        <div class="tx-row">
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
        </div>
      </li>
    {% empty %}
      <li class="muted">No transactions yet. Add one in the admin.</li>
    {% endfor %}
  </ul>
</section>
{% endblock %}
```

<img src="images/m2.png" alt="✓ Checkpoint 2: your balance, contacts and recent activity from the database" width="600">

*✓ Checkpoint 2: your balance, contacts and recent activity from the database*

**✓ Done when**

- [ ] runserver shows no errors and no red migration notes
- [ ] The home page shows your balance, your contacts and your 5 newest transactions
- [ ] Sent money shows as -₱ in red, cash in as +₱ in green
- [ ] At least one contact shows a photo; the others show initials
- [ ] The admin lists wallets, contacts and transactions
- [ ] requirements.txt lists Django and Pillow

## Challenge (optional)

*10 min*

Add a `@property first_name` to Contact that returns only the first word of the name, and show it under each avatar instead of the full name. Then make the heading say **Send again · 5 contacts** with the `length` filter. Do you need a migration? Why not?

## Think about it

**1.** Why didn't `makemigrations` create a table for TimeStampedModel?

**2.** You added `@property initials` to Contact. Does that need a new migration? Why or why not?

**3.** Amounts are saved without a minus sign. How does your page know that ₱500 to Maria Santos is money going **out**?

## Check your answers

Try every step yourself first. Then open **[the answers, explained](solution)**. For each part you will see the code, how it works, and why it is written that way.

## Common errors in this lab

| Error (or what you see) | Usual cause | Fix |
|---|---|---|
| `ImportError: Couldn't import Django. … Did you forget to activate a virtual environment?` | venv not active | Activate it; look for (.venv) |
| `python: can't open file '…manage.py': [Errno 2] No such file or directory` | Wrong folder, or startproject without the dot | cd to the folder that has manage.py |
| `Error: That port is already in use.` | A second runserver | Ctrl+C the old one, or run on 8001 |
| `TemplateDoesNotExist: wallet/dashboard.html` | Wrong folder, app not installed, or server not restarted | wallet/templates/wallet/; restart |
| `TemplateSyntaxError: Invalid block tag … 'static'. Did you forget to register or load this tag?` | `{% load static %}` missing | Add it at the top of base.html |
| `(fields.E210) Cannot use ImageField because Pillow is not installed.` | Pillow not in this venv | `python -m pip install Pillow` |
| `(models.E006) The field 'contact' clashes with the field 'contact' from model 'wallet.timestampedmodel'.` | `abstract = True` missing | Add class Meta: abstract = True |
| `OperationalError: no such table: wallet_wallet` | You didn't migrate | makemigrations, then migrate |
| `RuntimeError: Model class … isn't in an application in INSTALLED_APPS.` | App not listed | Add "wallet" to INSTALLED_APPS |
| `NameError: name 'Contact' is not defined` | Transaction written above Contact | Put class Contact first |
| The photo shows only its alt text; 404 for /media/… | `static()` missing from project urls.py | Add the two static() lines (Step 15) |

> [!TIP]
> Still stuck? The Module 5 deck has an **Error lookup** slide and a Common mistake slide for most errors above.
