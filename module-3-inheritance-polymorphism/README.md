# Module 3: Inheritance and Polymorphism

Every runnable example from the Module 3 slides, grouped by topic. The number in each file name is the slide number.
Open a terminal in a topic folder and run a file, for example:

```
python slide10_inh_example.py      # Windows
python3 slide10_inh_example.py     # macOS / Linux
```

Files that end in `_wrong.py` show a common mistake **on purpose**: they crash or print the wrong answer. Run them to see the
problem, then compare with the `_fixed.py` file.

**Exercises**

- [Lab 3: Jeepney, tricycle and bus fare calculator](lab-3) and [its answers, explained](lab-3/solution)
- [Try it yourself: 3 short tasks](try-it-yourself), each with an explained answer

### Start here

| Slide | What it shows | File |
|---|---|---|
| 5 | By the end, you will be able to read every line of this | [slide05_big_picture.py](start-here/slide05_big_picture.py) |

### Topic 1: Inheritance

| Slide | What it shows | File |
|---|---|---|
| 10 | PerishableProduct inherits everything from Product | [slide10_inh_example.py](topic-01-inheritance/slide10_inh_example.py) |
| 12 | Check the family: isinstance() and issubclass() | [slide12_inh_isinstance.py](topic-01-inheritance/slide12_inh_isinstance.py) |
| 13 | Forgetting the parent in brackets | [slide13_inh_mistake_1_wrong.py](topic-01-inheritance/slide13_inh_mistake_1_wrong.py)<br>[slide13_inh_mistake_1_fixed.py](topic-01-inheritance/slide13_inh_mistake_1_fixed.py) |
| 14 | Writing the child before the parent | [slide14_inh_mistake_2_wrong.py](topic-01-inheritance/slide14_inh_mistake_2_wrong.py)<br>[slide14_inh_mistake_2_fixed.py](topic-01-inheritance/slide14_inh_mistake_2_fixed.py) |

### Topic 2: Method Overriding

| Slide | What it shows | File |
|---|---|---|
| 18 | A jeepney computes its own fare | [slide18_ovr_example_1.py](topic-02-method-overriding/slide18_ovr_example_1.py) |
| 19 | Override data, not just methods: VAT-exempt rice | [slide19_ovr_example_2.py](topic-02-method-overriding/slide19_ovr_example_2.py) |
| 20 | A typo in the method name: no error, wrong answer | [slide20_ovr_mistake_wrong.py](topic-02-method-overriding/slide20_ovr_mistake_wrong.py)<br>[slide20_ovr_mistake_fixed.py](topic-02-method-overriding/slide20_ovr_mistake_fixed.py) |
| 23 | PerishableProduct adds an expiry date | [slide23_super_example_1.py](topic-02-method-overriding/slide23_super_example_1.py) |
| 24 | Extend `__str__`: the parent’s text plus the expiry | [slide24_super_example_2.py](topic-02-method-overriding/slide24_super_example_2.py) |
| 26 | Forgetting `super().__init__()` | [slide26_super_mistake_1_wrong.py](topic-02-method-overriding/slide26_super_mistake_1_wrong.py)<br>[slide26_super_mistake_1_fixed.py](topic-02-method-overriding/slide26_super_mistake_1_fixed.py) |
| 27 | Passing self to `super().__init__()` | [slide27_super_mistake_2_wrong.py](topic-02-method-overriding/slide27_super_mistake_2_wrong.py)<br>[slide27_super_mistake_2_fixed.py](topic-02-method-overriding/slide27_super_mistake_2_fixed.py) |

### Topic 3: Polymorphism

| Slide | What it shows | File |
|---|---|---|
| 30 | Polymorphism in Python’s own len() and + | [slide30_poly_builtin.py](topic-03-polymorphism/slide30_poly_builtin.py) |
| 32 | One loop prices three kinds of ride | [slide32_poly_example_1.py](topic-03-polymorphism/slide32_poly_example_1.py) |
| 33 | Duck typing: no parent needed, just the same method | [slide33_poly_example_2.py](topic-03-polymorphism/slide33_poly_example_2.py) |
| 34 | A parent that says “every child must define fare()” | [slide34_poly_abstract.py](topic-03-polymorphism/slide34_poly_abstract.py) |
| 35 | The child forgot to override fare() | [slide35_poly_mistake_wrong.py](topic-03-polymorphism/slide35_poly_mistake_wrong.py)<br>[slide35_poly_mistake_fixed.py](topic-03-polymorphism/slide35_poly_mistake_fixed.py) |

### Topic 4: Member Visibility

| Slide | What it shows | File |
|---|---|---|
| 39 | One underscore: a polite “please don’t” | [slide39_vis_example_1.py](topic-04-member-visibility/slide39_vis_example_1.py) |
| 40 | Two underscores: Python renames the attribute<br>*(the file ends with an error on purpose)* | [slide40_vis_example_2.py](topic-04-member-visibility/slide40_vis_example_2.py) |
| 41 | Share protected data safely: a read-only property<br>*(the file ends with an error on purpose)* | [slide41_vis_property.py](topic-04-member-visibility/slide41_vis_property.py) |
| 43 | A child class can’t see the parent’s `__private` name | [slide43_vis_mistake_wrong.py](topic-04-member-visibility/slide43_vis_mistake_wrong.py)<br>[slide43_vis_mistake_fixed.py](topic-04-member-visibility/slide43_vis_mistake_fixed.py) |

### Extras (self-study)

| Slide | What it shows | File |
|---|---|---|
| 46 | A Jeepney that has a Driver | [slide46_gz_hasa.py](extras/slide46_gz_hasa.py) |
| 48 | Ride as an abstract class<br>*(the file ends with an error on purpose)* | [slide48_gz_abc.py](extras/slide48_gz_abc.py) |
| 49 | A typo in the child’s method name | [slide49_gz_abc_mistake_wrong.py](extras/slide49_gz_abc_mistake_wrong.py)<br>[slide49_gz_abc_mistake_fixed.py](extras/slide49_gz_abc_mistake_fixed.py) |
| 51 | A senior-discount mixin for any fare | [slide51_gz_mixin.py](extras/slide51_gz_mixin.py) |
| 52 | Mixin on the wrong side: the discount never runs | [slide52_gz_mixin_mistake_wrong.py](extras/slide52_gz_mixin_mistake_wrong.py)<br>[slide52_gz_mixin_mistake_fixed.py](extras/slide52_gz_mixin_mistake_fixed.py) |

### Try it yourself: answers

The tasks and the explanations are on the [Try it yourself page](try-it-yourself).

| Slide | What it shows | File |
|---|---|---|
| 60 | ComboMeal extends MenuItem with super() | [slide60_answer_1.py](try-it-yourself/slide60_answer_1.py) |
| 61 | Barangay fees with one loop | [slide61_answer_2.py](try-it-yourself/slide61_answer_2.py) |
| 62 | A private PIN with name mangling | [slide62_answer_3.py](try-it-yourself/slide62_answer_3.py) |
