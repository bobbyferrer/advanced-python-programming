# Put PesoWallet online

Put your finished PesoWallet on the internet, so that anyone with the address can open it. This handout is optional and is not graded.

## How it works

To **deploy** is to put your app on a **server**, a computer that is always online. Django builds each page with Python at the moment someone visits, so the server must be able to run Python. **PythonAnywhere** does that, and its free plan keeps your SQLite database and photos. Netlify can't run Django, so use it only for a personal page that links to your project.

1. You push PesoWallet from your laptop to GitHub.
2. PythonAnywhere copies the code from GitHub and runs it.
3. Visitors open your web address in any browser.

> [!WARNING]
> PesoWallet has no login page, so **any visitor can press Cash in and Send money**. That is fine for a practice app with pretend money. Use **sample names and numbers only**, never real ones.

## Before you start

- PesoWallet Part 2 runs on your laptop with no errors.
- Your secret key is in `wallet_site/local_key.py`, and `.gitignore` lists `local_key.py` (Lab 5, Step 6).
- `requirements.txt` is up to date: in `mywallet` with (.venv) on, run `pip freeze > requirements.txt`.
- Everything is committed and pushed to your public **mywallet** repository.
- You have a free **Beginner** account from [pythonanywhere.com](https://www.pythonanywhere.com). Your username becomes part of your web address.

In every step, type your PythonAnywhere username, in lower case, in place of **yourname**.

## Put it online

### Step 1: Copy your code to PythonAnywhere

Open the **Consoles** tab and click **Bash**. This is a terminal on their server. It runs Linux, so use these commands even if your laptop runs Windows.

**PythonAnywhere · Bash console**

```bash
git clone https://github.com/YOUR-GITHUB-NAME/mywallet.git
cd mywallet
```

### Step 2: Make a virtual environment and install the packages

The server needs its own .venv, because yours stayed on your laptop. Installing can take a few minutes.

**PythonAnywhere · Bash console**

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Step 3: Make a new secret key for the live site

Your laptop's `local_key.py` is not on GitHub, so the server has none yet. This command makes a new random key and saves it in the right file. Type it on one line.

**PythonAnywhere · Bash console**

```bash
python -c "import secrets; print('SECRET_KEY =', repr(secrets.token_urlsafe(50)))" > wallet_site/local_key.py
```

It prints nothing. That means it worked.

### Step 4: Create the database

Your laptop's database is not on GitHub either, so make a new one. `loaddata` adds the sample wallet from Lab 5. Skip that line if you don't have `sample_wallet.json`.

**PythonAnywhere · Bash console**

```bash
python manage.py migrate
python manage.py loaddata sample_wallet
python manage.py createsuperuser
```

> [!WARNING]
> Choose a **strong password**. Your admin page will be on the public internet.

### Step 5: Add settings for the live site

Open the **Files** tab, go to `mywallet/wallet_site` and create `settings_live.py`:

**wallet_site/settings_live.py · on the server only**

```python
from .settings import *

DEBUG = False
SITE = "yourname.pythonanywhere.com"
ALLOWED_HOSTS = [SITE]
CSRF_TRUSTED_ORIGINS = ["https://" + SITE]
STATIC_ROOT = BASE_DIR / "staticfiles"
```

- `import *` brings in all your normal settings. The lines below it replace only what must change, like overriding in Module 3.
- `DEBUG = False` hides your code from visitors when an error happens.
- `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS` name the address that Django may answer to and accept forms from.

Then collect all the CSS files into one folder:

**PythonAnywhere · Bash console**

```bash
python manage.py collectstatic --settings=wallet_site.settings_live
```

**✓ You should see (the number may differ)**

```text
128 static files copied to '/home/yourname/mywallet/staticfiles'.
```

### Step 6: Connect everything in the Web tab

1. Open the **Web** tab and click **Add a new web app**.
2. Choose **Manual configuration**, not the Django option, which makes a new empty project. Then choose **Python 3.13**.
3. Fill in these boxes:

| Box in the Web tab | What to type |
|---|---|
| Virtualenv | `/home/yourname/mywallet/.venv` |
| Static files: URL `/static/` | `/home/yourname/mywallet/staticfiles` |
| Static files: URL `/media/` | `/home/yourname/mywallet/media` |

Click the **WSGI configuration file** link. Delete everything in it, type this, and save. **WSGI** is the standard way a web server talks to a Python app.

**WSGI configuration file**

```python
import os
import sys

path = "/home/yourname/mywallet"
if path not in sys.path:
    sys.path.append(path)

os.environ["DJANGO_SETTINGS_MODULE"] = "wallet_site.settings_live"

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

### Step 7: Open your site

Click the **Reload** button in the Web tab. Then open **https://yourname.pythonanywhere.com**. You should see the PesoWallet home page with its colors.

## The site doesn't look right?

The **Web** tab links to your **error log**. Read its last lines first.

| What you see | Why | Fix |
|---|---|---|
| `Bad Request (400)` | The address is not in ALLOWED_HOSTS | Fix SITE in settings_live.py, then Reload |
| The page has no colors or layout | The CSS files were not found | Run collectstatic, check the /static/ row, then Reload |
| Contact photos are missing | They are only on your laptop | Check the /media/ row, then add them in the live admin |
| `No module named 'wallet_site.local_key'` | The server has no secret key file | Do step 3, then Reload |
| Another `ModuleNotFoundError` in the error log | A wrong path, or packages are not installed | Check the path in the WSGI file and the Virtualenv box. Run pip install again |
| `no such table: wallet_wallet` | The database was not created | Run migrate in the Bash console |
| Your changes don't show | The server still runs the old copy | Click Reload in the Web tab |

## Keep it running

When you change your code, commit and push it from your laptop. Then open a Bash console:

**PythonAnywhere · Bash console**

```bash
cd ~/mywallet
source .venv/bin/activate
git pull
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --settings=wallet_site.settings_live
```

Click **Reload** in the Web tab.

> [!NOTE]
> A free web app runs for **one month** at a time. Before it ends, sign in, open the **Web** tab and click **Run until 1 month from today**. If you miss the date, sign in and click the button to start it again. The free plan has one web app and 512 MB of space (checked December 2026).

**✓ Done when**

- [ ] PesoWallet opens at your own web address
- [ ] It shows sample data only
- [ ] `local_key.py` and `settings_live.py` are not on GitHub
- [ ] The monthly renewal is in my calendar

## What to do next

- **Show it:** write a README.md with a screenshot and your live link. Pin the repository on your GitHub profile, and add both links to your résumé and LinkedIn.
- **Improve it:** add one small feature of your own, a login page, or more tests in tests.py.
- **Keep learning:** redo the labs without the answers, then read the official [Django tutorial](https://docs.djangoproject.com/en/5.2/intro/tutorial01/) and [Python tutorial](https://docs.python.org/3.13/tutorial/).
