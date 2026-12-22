# Advanced Python Programming: source code

The code for every module and lab in the course, ready to download and run.

| Module | Slide examples | Exercise |
|---|---|---|
| 1. Object-Oriented Programming | [module-1-oop](module-1-oop) | [Lab 1: store inventory](module-1-oop/lab-1) |
| 2. Decorators | [module-2-decorators](module-2-decorators) | [Lab 2: upgrade the inventory](module-2-decorators/lab-2) |
| 3. Inheritance and Polymorphism | [module-3-inheritance-polymorphism](module-3-inheritance-polymorphism) | [Lab 3: fare calculator](module-3-inheritance-polymorphism/lab-3) |
| 4. Exception Handling | [module-4-exception-handling](module-4-exception-handling) | [Lab 4: e-wallet errors](module-4-exception-handling/lab-4) |
| 5. Django Foundations | [module-5-django-foundations](module-5-django-foundations) | [Lab 5: PesoWallet Part 1](module-5-django-foundations#lab-5-build-pesowallet-part-1) |
| 6. Django Forms and Capstone | [module-6-forms-capstone](module-6-forms-capstone) | [Lab 6: PesoWallet Part 2](module-6-forms-capstone#lab-6-build-pesowallet-part-2) |

## Get the code

**Without Git:** click the green **Code** button, choose **Download ZIP**, then unzip it.

**With Git:** click **Code**, copy the HTTPS address, then run `git clone` followed by that address.

## Find an example

1. Open the module folder. Its page lists every example with its slide number.
2. File names start with the slide number: `slide21_class_example.py` is the example on slide 21.
3. Open a terminal in the folder that holds the file and run it:

```
python slide21_class_example.py      # Windows
python3 slide21_class_example.py     # macOS / Linux
```

Files that end in `_wrong.py` contain a mistake on purpose. The `_fixed.py` file beside each one is the correct version.

## What you need

- Python 3.12 or 3.13
- Modules 1 to 4: nothing else
- Modules 5 and 6: Django 5.2 and Pillow, installed from each project's `requirements.txt`

All names, balances, fares and prices are sample data for practice.
