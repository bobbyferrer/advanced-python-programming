# Module 5: Django Foundations

You build **PesoWallet Part 1**, a practice e-wallet website. It uses no real money.
Each folder below is a complete project that runs by itself, saved at one point in the lesson.

| Folder | Slides | What works |
|---|---|---|
| [step-1-function-view](step-1-function-view) | 27-28 | Your first page, from a function view |
| [step-2-class-based-view](step-2-class-based-view) | 32 | The same page, from a class |
| [step-3-first-template](step-3-first-template) | 37-38 | A template that shows data sent by the view |
| [checkpoint-1](checkpoint-1) | 42-47 | Styled home page: `base.html`, CSS and `TemplateView`, with sample data |
| [checkpoint-2](checkpoint-2) | 54-81 | Models, admin and contact photos; the home page reads the database. **End of Part 1** |
| [sample-photos](sample-photos) | | Pictures to upload for your contacts |
| [try-it-yourself](try-it-yourself) | 91-93 | Three short practice tasks, each with an explained answer |

## Run a project

Open a terminal in one of the step or checkpoint folders, then:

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
python manage.py runserver
```

Open http://127.0.0.1:8000/. Press Ctrl+C in the terminal to stop the server.

In `checkpoint-2`, run these two commands after `migrate` to load the sample wallet and create your admin login
(the admin is at http://127.0.0.1:8000/admin/):

```
python manage.py loaddata sample_wallet
python manage.py createsuperuser
```

If you see *no such table*, you skipped `migrate`. If you see *No module named 'django'*, the virtual environment is not active.

## Lab 5: Build PesoWallet Part 1

**[Open the full Lab 5 exercise](lab-5)**, then check **[the answers, explained](lab-5/solution)**.

Start with an empty folder and follow the steps. Use this code to compare with yours:

- After Checkpoint 1, compare with [checkpoint-1](checkpoint-1).
- After Checkpoint 2, compare with [checkpoint-2](checkpoint-2).
- `style.css` is in [checkpoint-1/wallet/static/wallet/css](checkpoint-1/wallet/static/wallet/css). Copy it; you don't have to type it.
- The sample data is [sample_wallet.json](checkpoint-2/wallet/fixtures/sample_wallet.json).
- Challenge answer: [lab-5-challenge-solution](lab-5-challenge-solution) has the two files that change. Copy them over the same files in `checkpoint-2`.

The worksheet and slides call the finished Part 1 the `part-1` folder of the PesoWallet repository. It is the same code as `checkpoint-2`.
