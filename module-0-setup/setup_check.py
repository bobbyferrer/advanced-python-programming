"""Module 0: checks that your computer is ready for the course.

Run it from the module-0-setup folder with (.venv) on:
    python setup_check.py
"""
import subprocess
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path


def git_works():
    try:
        return subprocess.run(["git", "--version"], capture_output=True).returncode == 0
    except FileNotFoundError:
        return False


def git_setting(name):
    try:
        result = subprocess.run(["git", "config", "--global", name], capture_output=True, text=True)
    except FileNotFoundError:
        return False
    return result.stdout.strip() != ""


def installed(package, wanted=""):
    try:
        return version(package).startswith(wanted)
    except PackageNotFoundError:
        return False


course = Path(__file__).resolve().parent.parent
checks = [
    ("Python 3.12 or 3.13", sys.version_info[:2] in [(3, 12), (3, 13)]),
    ("Git", git_works()),
    ("Git name and email", git_setting("user.name") and git_setting("user.email")),
    ("Course files", (course / "module-1-oop").is_dir()),
    ("Virtual environment is on", sys.prefix != sys.base_prefix),
    ("Django 5.2", installed("Django", "5.2")),
    ("Pillow", installed("Pillow")),
]

for name, ok in checks:
    print("OK  " if ok else "FIX ", name)

if all(ok for name, ok in checks):
    print("Ready for class!")
else:
    print("Not ready yet. Fix the lines marked FIX, then run this file again.")
