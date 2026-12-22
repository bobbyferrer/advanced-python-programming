# Module 4: Exception Handling

Every runnable example from the Module 4 slides, grouped by topic. The number in each file name is the slide number.
Open a terminal in a topic folder and run a file, for example:

```
python slide16_try_example_1.py      # Windows
python3 slide16_try_example_1.py     # macOS / Linux
```

Files that end in `_wrong.py` show a common mistake **on purpose**: they crash or print the wrong answer. Run them to see the
problem, then compare with the `_fixed.py` file.

> A traceback shows line numbers one higher than on the slides, because each file here starts with a comment that names its slide.

**Exercises**

- [Lab 4: E-wallet that handles every bad payment](lab-4) and [its answers, explained](lab-4/solution)
- [Try it yourself: 3 short tasks](try-it-yourself), each with an explained answer

### Start here

| Slide | What it shows | File |
|---|---|---|
| 5 | By the end, you will be able to read every line of this | [slide05_big_picture.py](start-here/slide05_big_picture.py) |

### Topic 1: Introducing Exceptions

| Slide | What it shows | File |
|---|---|---|
| 9 | How to read a traceback: start at the last line<br>*(the file ends with an error on purpose)* | [slide09_exc_traceback.py](topic-01-introducing-exceptions/slide09_exc_traceback.py) |
| 12 | Peso amounts with commas | [slide12_exc_mistake_wrong.py](topic-01-introducing-exceptions/slide12_exc_mistake_wrong.py)<br>[slide12_exc_mistake_fixed.py](topic-01-introducing-exceptions/slide12_exc_mistake_fixed.py) |

### Topic 2: Handling Exceptions using try-except

| Slide | What it shows | File |
|---|---|---|
| 16 | Catch a bad fare instead of crashing | [slide16_try_example_1.py](topic-02-try-except/slide16_try_example_1.py) |
| 17 | Skip bad entries in a loop and keep counting | [slide17_try_example_2.py](topic-02-try-except/slide17_try_example_2.py) |
| 18 | Catching the wrong error type | [slide18_try_mistake_1_wrong.py](topic-02-try-except/slide18_try_mistake_1_wrong.py)<br>[slide18_try_mistake_1_fixed.py](topic-02-try-except/slide18_try_mistake_1_fixed.py) |
| 19 | A bare except hides your real bug | [slide19_try_mistake_2_wrong.py](topic-02-try-except/slide19_try_mistake_2_wrong.py)<br>[slide19_try_mistake_2_fixed.py](topic-02-try-except/slide19_try_mistake_2_fixed.py) |

### Topic 3: Handling Multiple Exceptions

| Slide | What it shows | File |
|---|---|---|
| 23 | One function, three possible errors | [slide23_multi_example_1.py](topic-03-multiple-exceptions/slide23_multi_example_1.py) |
| 24 | Group errors in a tuple | [slide24_multi_example_2.py](topic-03-multiple-exceptions/slide24_multi_example_2.py) |
| 25 | Putting the general error first | [slide25_multi_mistake_wrong.py](topic-03-multiple-exceptions/slide25_multi_mistake_wrong.py)<br>[slide25_multi_mistake_fixed.py](topic-03-multiple-exceptions/slide25_multi_mistake_fixed.py) |

### Topic 4: Passing the Exception Object

| Slide | What it shows | File |
|---|---|---|
| 29 | Split a bill and show the real reason | [slide29_as_example_1.py](topic-04-exception-object/slide29_as_example_1.py) |
| 30 | Keep an error log with e | [slide30_as_example_2.py](topic-04-exception-object/slide30_as_example_2.py) |
| 31 | Using e after the except block ends | [slide31_as_mistake_wrong.py](topic-04-exception-object/slide31_as_mistake_wrong.py)<br>[slide31_as_mistake_fixed.py](topic-04-exception-object/slide31_as_mistake_fixed.py) |

### Topic 5: Using the else Block

| Slide | What it shows | File |
|---|---|---|
| 34 | Top up a wallet only when the amount is valid | [slide34_else_example.py](topic-05-else-block/slide34_else_example.py) |
| 35 | Too much code in try gives the wrong message | [slide35_else_mistake_wrong.py](topic-05-else-block/slide35_else_mistake_wrong.py)<br>[slide35_else_mistake_fixed.py](topic-05-else-block/slide35_else_mistake_fixed.py) |

### Topic 6: Using the finally Block

| Slide | What it shows | File |
|---|---|---|
| 37 | Close the cash drawer after every sale | [slide37_finally_example.py](topic-06-finally-block/slide37_finally_example.py) |
| 40 | Send money: success, failure, and a log every time | [slide40_ef_example_1.py](topic-06-finally-block/slide40_ef_example_1.py) |
| 41 | finally runs even after return, and even before a crash<br>*(the file ends with an error on purpose)* | [slide41_ef_example_2.py](topic-06-finally-block/slide41_ef_example_2.py) |
| 43 | Blocks in the wrong order | [slide43_ef_mistake_wrong.py](topic-06-finally-block/slide43_ef_mistake_wrong.py)<br>[slide43_ef_mistake_fixed.py](topic-06-finally-block/slide43_ef_mistake_fixed.py) |

### Topic 7: Raising Exceptions

| Slide | What it shows | File |
|---|---|---|
| 47 | A wallet that refuses bad payments<br>*(the file ends with an error on purpose)* | [slide47_raise_example_1.py](topic-07-raising-exceptions/slide47_raise_example_1.py) |
| 48 | raise in a @property setter (Module 2) | [slide48_raise_example_2.py](topic-07-raising-exceptions/slide48_raise_example_2.py) |
| 49 | Raising a plain string | [slide49_raise_mistake_wrong.py](topic-07-raising-exceptions/slide49_raise_mistake_wrong.py)<br>[slide49_raise_mistake_fixed.py](topic-07-raising-exceptions/slide49_raise_mistake_fixed.py) |

### Topic 8: Creating Your Own Exception Types

| Slide | What it shows | File |
|---|---|---|
| 53 | SoldOutError: a helper raises, the caller catches | [slide53_custom_example_1.py](topic-08-custom-exceptions/slide53_custom_example_1.py) |
| 54 | Carry extra data in your error | [slide54_custom_example_2.py](topic-08-custom-exceptions/slide54_custom_example_2.py) |
| 55 | Catch a whole family with the parent class | [slide55_custom_example_3.py](topic-08-custom-exceptions/slide55_custom_example_3.py) |
| 56 | Forgetting to inherit from Exception<br>*(the fixed file ends with an error on purpose)* | [slide56_custom_mistake_1_wrong.py](topic-08-custom-exceptions/slide56_custom_mistake_1_wrong.py)<br>[slide56_custom_mistake_1_fixed.py](topic-08-custom-exceptions/slide56_custom_mistake_1_fixed.py) |
| 57 | A custom `__init__` without super(): strange message | [slide57_custom_mistake_2_wrong.py](topic-08-custom-exceptions/slide57_custom_mistake_2_wrong.py)<br>[slide57_custom_mistake_2_fixed.py](topic-08-custom-exceptions/slide57_custom_mistake_2_fixed.py) |

### Try it yourself: answers

The tasks and the explanations are on the [Try it yourself page](try-it-yourself).

| Slide | What it shows | File |
|---|---|---|
| 64 | parse_km raises, the loop catches | [slide64_answer_1.py](try-it-yourself/slide64_answer_1.py) |
| 65 | Carinderia orders with else and finally | [slide65_answer_2.py](try-it-yourself/slide65_answer_2.py) |
| 66 | BlockedWordError: helper raises, caller catches | [slide66_answer_3.py](try-it-yourself/slide66_answer_3.py) |
