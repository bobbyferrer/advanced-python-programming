# Module 6: Django Forms and Capstone

You finish the e-wallet as **PesoWallet Part 2**. Each project folder below is complete and runs by itself.

| Folder | Slides | What works |
|---|---|---|
| [checkpoint-3](checkpoint-3) | 10-38 | History page with filters, receipt and contact pages, wallet rules with custom exceptions |
| [cash-in-version-1](cash-in-version-1) | 43-47 | Checkpoint 3 plus the first, short version of the Cash in form |
| [checkpoint-4](checkpoint-4) | 51-67 | Cash in and Send money with validation, error and success messages, and logging. **The finished app** |
| [try-it-yourself](try-it-yourself) | 80-82 | Three short practice tasks, each with an explained answer |
| [put-pesowallet-online](put-pesowallet-online) | | Optional handout for after the course: put your app on the internet |

## Run a project

Open a terminal in `checkpoint-3`, `cash-in-version-1` or `checkpoint-4`, then:

**Windows**
```
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux**
```
python3 -m venv .venv
source .venv/bin/activate
```

**Both**
```
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata sample_wallet
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/. Press Ctrl+C in the terminal to stop the server.

If you see *no such table*, you skipped `migrate`. If you see *No module named 'django'*, the virtual environment is not active.

Run the automatic tests with `python manage.py test`.

## Lab 6: Build PesoWallet Part 2

**[Open the full Lab 6 exercise](lab-6)**, then check **[the answers, explained](lab-6/solution)**.

Continue your own project from Lab 5 and follow the steps. If your Part 1 is not finished, start from
[Module 5, checkpoint-2](../module-5-django-foundations/checkpoint-2).

- After Checkpoint 3, compare with [checkpoint-3](checkpoint-3).
- After Checkpoint 4, compare with [checkpoint-4](checkpoint-4).
- Challenge answer: [lab-6-challenge-solution](lab-6-challenge-solution) has the two files that change. Copy them over the same files in `checkpoint-4`.

The worksheet and slides call the finished app the `part-2` folder of the PesoWallet repository. It is the same code as `checkpoint-4`.

## Where Modules 1 to 4 appear in the app

| Module | Look in `checkpoint-4/wallet/` |
|---|---|
| 1. Classes and objects | `models.py`: `Wallet`, `Contact`, `Transaction` and their `__str__` |
| 2. Decorators | `models.py`: `@property`, `@classmethod get_main()` and `recent()` |
| 3. Inheritance | `models.py`: `TimeStampedModel`; `views.py`: `get_context_data()` with `super()` |
| 4. Exceptions | `exceptions.py`; `views.py`: `send_money()` with try / except / else / finally |
