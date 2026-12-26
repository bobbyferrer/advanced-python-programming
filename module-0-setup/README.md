# Module 0: Start Here

Do this at home, and finish at least **2 days before Session 1** so there is time to help you. Plan about 2 hours. The [Module 0 slides](https://claude.ai/artifact/ND42UF2ZTigEc2fvLQg5yX) show every step with explanations. This page is the short version.

After this module you can set up a Python project, repair a broken script and publish it to GitHub without help.

## 1. Open a terminal

A **terminal** is a window where you type commands. Press Enter after each command.

- **Windows:** press the Windows key, type `powershell`, and open **Windows PowerShell**.
- **macOS:** press Command + Space, type `terminal`, and press Return.
- **Linux (Ubuntu):** press Ctrl + Alt + T.

## 2. Install the tools

- **Python 3.13** from [python.org: Python 3.13.17](https://www.python.org/downloads/release/python-31317/). On Windows, tick **Add python.exe to PATH**. Python 3.12 is fine too.
- **VS Code** from [code.visualstudio.com](https://code.visualstudio.com), with the **Python** extension by Microsoft. Any other editor works.
- **Git** from [git-scm.com](https://git-scm.com), and a free [GitHub](https://github.com) account.

**Ubuntu 24.04** already has Python 3.12. Add Git and the virtual environment tool:

```
sudo apt update
sudo apt install git python3.12-venv
```

Close the terminal, open a new one, and check the Python version.

| System | Type | You should see |
|---|---|---|
| Windows | `py -3.13 --version` | `Python 3.13.17` |
| macOS | `python3.13 --version` | `Python 3.13.17` |
| Ubuntu 24.04 | `python3.12 --version` | `Python 3.12.` and a number |

If you chose Python 3.12 on Windows or macOS, type 3.12 in place of 3.13 on this page.

## 3. Tell Git who you are

Git puts your name and email on everything you save. Use your own name. For the email, use the private address that GitHub shows under **Settings, Emails**. It ends in `users.noreply.github.com`.

```
git config --global user.name "Juan Dela Cruz"
git config --global user.email "YOUR-GITHUB-EMAIL"
git config --global user.name
```

The last command prints your name.

## 4. Get the course files

If the `python-course` folder already exists, skip the `mkdir` line.

Windows · PowerShell

```
mkdir C:\python-course
cd C:\python-course
git clone https://github.com/bobbyferrer/advanced-python-programming
```

macOS / Linux · Terminal

```
mkdir ~/python-course
cd ~/python-course
git clone https://github.com/bobbyferrer/advanced-python-programming
```

You should see `Cloning into 'advanced-python-programming'...` and then some progress lines.

## 5. Make a virtual environment

A **virtual environment** is a private box of packages for one project. Stay in the `python-course` folder.

Windows · PowerShell

```
py -3.13 -m venv .venv
.venv\Scripts\activate
```

macOS · Terminal

```
python3.13 -m venv .venv
source .venv/bin/activate
```

Ubuntu 24.04 · Terminal

```
python3.12 -m venv .venv
source .venv/bin/activate
```

The **prompt**, the text before your cursor, now starts with `(.venv)`. Then, on every system:

```
cd advanced-python-programming
cd module-0-setup
python -m pip install -r requirements.txt
```

Near the end you should see a line that starts with `Successfully installed` and lists Django (the web tool for Modules 5 and 6) and pillow (for photos).

If PowerShell says **running scripts is disabled on this system**, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, answer Y, then activate again.

## 6. Check your setup

Stay in `module-0-setup`, with (.venv) on:

```
python setup_check.py
```

You should see:

```text
OK   Python 3.12 or 3.13
OK   Git
OK   Git name and email
OK   Course files
OK   Virtual environment is on
OK   Django 5.2
OK   Pillow
Ready for class!
```

| Line marked FIX | What to do |
|---|---|
| Python 3.12 or 3.13 | Close the terminal and **delete the `.venv` folder**. Install Python 3.13 if you don't have it, then do step 5 again |
| Git | Install Git, then open a new terminal |
| Git name and email | Do step 3 |
| Course files | Clone the course files again and run the check from there |
| Virtual environment is on | Go to `python-course` and run the activate command from step 5 |
| Django 5.2, Pillow | Turn on (.venv), then run the `pip install` command from step 5 |

## 7. Exercise: repair the store's sales report

A sari-sari store owner has a small program that adds up one day of sales. It does not run. It has **3 bugs**.

Start in `module-0-setup`, with (.venv) on. Make your own folder, copy the broken file into it, and run it.

Windows · PowerShell

```
mkdir C:\python-course\sales-report
copy daily_sales.py C:\python-course\sales-report
cd C:\python-course\sales-report
python daily_sales.py
```

macOS / Linux · Terminal

```
mkdir ~/python-course/sales-report
cp daily_sales.py ~/python-course/sales-report
cd ~/python-course/sales-report
python daily_sales.py
```

You should see an error that ends with:

```text
SyntaxError: expected ':'
```

1. Read the last line of the error. Then find the line number above it.
2. Open `sales-report/daily_sales.py` in your editor and fix that one bug.
3. Save the file and run it again in the same terminal. The next bug shows up.
4. Repeat until there is no error message.
5. Check the total with a calculator. The third bug gives **no error message**, only a wrong number.

When all 3 bugs are fixed, it prints:

```text
Rice (1 kg): 3 x ₱52 = ₱156
Sardines: 5 x ₱28 = ₱140
Soap: 2 x ₱35 = ₱70
Total sales: ₱366
```

## 8. Publish it to GitHub

A **repository** is one project's folder with its full history. A **commit** is a saved version with a message.

1. In VS Code choose **File, Open Folder** and pick the `sales-report` folder.
2. Click the **Source Control** icon on the left, then **Initialize Repository**.
3. Type the message `Repair the sales report` and click **Commit**. If VS Code asks to stage your changes, click **Yes**.
4. Press **F1**, type `Publish to GitHub`, and press Enter. Sign in when your browser opens.
5. Keep the name `sales-report` and choose the **public** repository.
6. Open your GitHub page. You should see `sales-report` with `daily_sales.py` in it.

## 9. Your turn: no steps this time

The store owner asks: **"Which item earned the most pesos today, and how much?"**

Change your program so that it also prints the answer. It must still be right when the numbers in `sold` change. Then save the change as a second commit and click **Sync Changes** to send it to GitHub.

New terminal? The virtual environment is off. Go to `python-course`, run the activate command from step 5, then go to `sales-report`.

Finished? Compare with [the answers, explained](solution).

## Done when

- [ ] `setup_check.py` says **Ready for class!**
- [ ] `daily_sales.py` prints ₱366 and the best seller
- [ ] `sales-report` is on your GitHub page with 2 commits
- [ ] You sent your instructor a screenshot of the setup check and the link to `sales-report`
- [ ] You sent a short note about one bug: what you expected, what you got and how you fixed it

Modules 1 to 4 need only Python. In Module 5 you make a new virtual environment for your own project, PesoWallet.

**Next:** [Module 1: Object-Oriented Programming](../module-1-oop)
