# Module 0: Start Here

Do this at home before Module 1. The [Module 0 slides](https://claude.ai/artifact/ND42UF2ZTigEc2fvLQg5yX) show every step with explanations. This page is the short version.

## 1. Install the tools

- **Python 3.13** from [python.org: Python 3.13.17](https://www.python.org/downloads/release/python-31317/). On Windows, tick **Add python.exe to PATH**. Python 3.12 is fine too.
- **VS Code** from [code.visualstudio.com](https://code.visualstudio.com), with the **Python** extension by Microsoft. Any other editor works.
- **Git** from [git-scm.com](https://git-scm.com), and a free [GitHub](https://github.com) account.

## 2. Get the course files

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

No Git yet? Click the green **Code** button on the [course page](https://github.com/bobbyferrer/advanced-python-programming), choose **Download ZIP**, unzip it into `python-course`, and rename the folder to `advanced-python-programming`.

## 3. Practice with a virtual environment

A **virtual environment** is a private box of packages for one project. Stay in the `python-course` folder.

Windows · PowerShell

```
python -m venv .venv
.venv\Scripts\activate
```

macOS / Linux · Terminal

```
python3.13 -m venv .venv
source .venv/bin/activate
```

Your prompt now starts with `(.venv)`. Then, on every system:

```
cd advanced-python-programming
cd module-0-setup
python -m pip install -r requirements.txt
```

If PowerShell says **running scripts is disabled on this system**, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, answer Y, then activate again.

## 4. Check that you are ready

Stay in `module-0-setup`, with (.venv) on:

```
python setup_check.py
```

You should see:

```text
OK   Python 3.12 or 3.13
OK   Git
OK   Course files
OK   Virtual environment is on
OK   Django 5.2
OK   Pillow
Ready for class!
```

| Line marked FIX | What to do |
|---|---|
| Python 3.12 or 3.13 | Install Python 3.13, delete the `.venv` folder, then do step 3 again |
| Git | Install Git, then open a new terminal |
| Course files | Clone the course files again and run the check from there |
| Virtual environment is on | Go to `python-course` and run the activate command from step 3 |
| Django 5.2, Pillow | Turn on (.venv), then run the `pip install` command from step 3 |

Modules 1 to 4 need only Python. In Module 5 you make a new virtual environment for your own project, PesoWallet.

**Next:** [Module 1: Object-Oriented Programming](../module-1-oop)
