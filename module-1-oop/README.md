# Module 1: Object-Oriented Programming

Every runnable example from the Module 1 slides, grouped by topic. The number in each file name is the slide number.
Open a terminal in a topic folder and run a file, for example:

```
python slide21_class_example.py      # Windows
python3 slide21_class_example.py     # macOS / Linux
```

Files that end in `_wrong.py` show a common mistake **on purpose**: they crash or print the wrong answer. Run them to see the
problem, then compare with the `_fixed.py` file.

**Exercises**

- [Lab 1: Sari-sari store inventory](lab-1) and [its answers, explained](lab-1/solution)
- [Repair exercise: fix a teammate's class](repair-exercise) and [its answers, explained](repair-exercise/solution)
- [Try it yourself: 3 short tasks](try-it-yourself), each with an explained answer

### Topic 2: What is an Object?

| Slide | What it shows | File |
|---|---|---|
| 12 | You already use objects: text and lists | [slide12_obj_example.py](topic-02-what-is-an-object/slide12_obj_example.py) |

### Topic 3: What is a Class?

| Slide | What it shows | File |
|---|---|---|
| 17 | The parts of a class, all in one place | [slide17_class_anatomy.py](topic-03-what-is-a-class/slide17_class_anatomy.py) |
| 18 | Forgetting the colon after the class name | [slide18_class_colon_wrong.py](topic-03-what-is-a-class/slide18_class_colon_wrong.py)<br>[slide18_class_colon_fixed.py](topic-03-what-is-a-class/slide18_class_colon_fixed.py) |

### Topic 4: Instantiating Objects

| Slide | What it shows | File |
|---|---|---|
| 21 | Make two Product objects from one class | [slide21_class_example.py](topic-04-instantiating-objects/slide21_class_example.py) |
| 22 | Forgetting the () when you make an object | [slide22_class_mistake_wrong.py](topic-04-instantiating-objects/slide22_class_mistake_wrong.py)<br>[slide22_class_mistake_fixed.py](topic-04-instantiating-objects/slide22_class_mistake_fixed.py) |

### Topic 5: Defining Constructors

| Slide | What it shows | File |
|---|---|---|
| 27 | Every product starts with a name, a price and stock | [slide27_init_example.py](topic-05-constructors/slide27_init_example.py) |
| 28 | Misspelling `__init__` | [slide28_init_mistake_1_wrong.py](topic-05-constructors/slide28_init_mistake_1_wrong.py)<br>[slide28_init_mistake_1_fixed.py](topic-05-constructors/slide28_init_mistake_1_fixed.py) |
| 29 | Leaving out a value the constructor needs | [slide29_init_mistake_2_wrong.py](topic-05-constructors/slide29_init_mistake_2_wrong.py)<br>[slide29_init_mistake_2_fixed.py](topic-05-constructors/slide29_init_mistake_2_fixed.py) |

### Topic 6: Declaring and Initializing Attributes

| Slide | What it shows | File |
|---|---|---|
| 32 | An e-wallet that starts with everything it needs | [slide32_attrinit_example.py](topic-06-initializing-attributes/slide32_attrinit_example.py) |
| 33 | Default values: make a parameter optional | [slide33_init_default.py](topic-06-initializing-attributes/slide33_init_default.py) |
| 34 | An attribute that only exists after a method runs | [slide34_attrinit_mistake_wrong.py](topic-06-initializing-attributes/slide34_attrinit_mistake_wrong.py)<br>[slide34_attrinit_mistake_fixed.py](topic-06-initializing-attributes/slide34_attrinit_mistake_fixed.py) |

### Topic 7: Accessing Attributes

| Slide | What it shows | File |
|---|---|---|
| 37 | Read, change and list a product’s attributes | [slide37_attr_example.py](topic-07-accessing-attributes/slide37_attr_example.py) |
| 38 | Inside the class use self; outside use the object’s name | [slide38_access_inside.py](topic-07-accessing-attributes/slide38_access_inside.py) |
| 39 | A typo in an attribute name | [slide39_attr_mistake_wrong.py](topic-07-accessing-attributes/slide39_attr_mistake_wrong.py)<br>[slide39_attr_mistake_fixed.py](topic-07-accessing-attributes/slide39_attr_mistake_fixed.py) |

### Topic 8: Declaring Methods

| Slide | What it shows | File |
|---|---|---|
| 42, 46 | Add three methods to Product | [slide42_method_example_1.py](topic-08-declaring-methods/slide42_method_example_1.py) |
| 44 | Forgetting self in a method | [slide44_method_mistake_wrong.py](topic-08-declaring-methods/slide44_method_mistake_wrong.py)<br>[slide44_method_mistake_fixed.py](topic-08-declaring-methods/slide44_method_mistake_fixed.py) |

### Topic 9: Calling Methods

| Slide | What it shows | File |
|---|---|---|
| 48 | A method can call another method with self | [slide48_call_self.py](topic-09-calling-methods/slide48_call_self.py) |
| 49 | Forgetting the () when you call a method | [slide49_call_mistake_wrong.py](topic-09-calling-methods/slide49_call_mistake_wrong.py)<br>[slide49_call_mistake_fixed.py](topic-09-calling-methods/slide49_call_mistake_fixed.py) |

### Topic 10: Passing by Reference

| Slide | What it shows | File |
|---|---|---|
| 52 | Two names, one e-wallet | [slide52_ref_example.py](topic-10-passing-by-reference/slide52_ref_example.py) |
| 54 | A function that pays a jeepney fare from an e-wallet | [slide54_ref_func_example.py](topic-10-passing-by-reference/slide54_ref_func_example.py) |
| 56 | Replacing a parameter does not change the caller | [slide56_ref_rebind_example.py](topic-10-passing-by-reference/slide56_ref_rebind_example.py) |
| 57 | Thinking = makes a copy of an object | [slide57_ref_mistake_wrong.py](topic-10-passing-by-reference/slide57_ref_mistake_wrong.py)<br>[slide57_ref_mistake_fixed.py](topic-10-passing-by-reference/slide57_ref_mistake_fixed.py) |

### Topic 11: Comparing Objects

| Slide | What it shows | File |
|---|---|---|
| 60 | Without `__eq__`, equal-looking products are not == | [slide60_compare_example.py](topic-11-comparing-objects/slide60_compare_example.py) |
| 62, 63 | Write `__eq__` so equal data means equal products | [slide62_eq_example_1.py](topic-11-comparing-objects/slide62_eq_example_1.py) |
| 64 | Write `__str__` so print() shows a friendly label | [slide64_str_example.py](topic-11-comparing-objects/slide64_str_example.py) |
| 65 | Printing inside `__str__` instead of returning | [slide65_str_mistake_wrong.py](topic-11-comparing-objects/slide65_str_mistake_wrong.py)<br>[slide65_str_mistake_fixed.py](topic-11-comparing-objects/slide65_str_mistake_fixed.py) |
| 66 | `__eq__` crashes when compared with a different type | [slide66_eq_mistake_wrong.py](topic-11-comparing-objects/slide66_eq_mistake_wrong.py)<br>[slide66_eq_mistake_fixed.py](topic-11-comparing-objects/slide66_eq_mistake_fixed.py) |

### Extras (self-study)

| Slide | What it shows | File |
|---|---|---|
| 69 | The clearance request, written as a class | [slide69_gf_design_code.py](extras/slide69_gf_design_code.py) |
| 70 | print() on a list ignores your `__str__` | [slide70_gf_repr_problem.py](extras/slide70_gf_repr_problem.py) |
| 71 | Add `__repr__` so lists of objects are readable | [slide71_gf_repr.py](extras/slide71_gf_repr.py) |
| 73, 74 | A Store class that holds a list of Product objects | [slide73_gf_comp_1.py](extras/slide73_gf_comp_1.py) |
| 75 | A list as a default value is shared by every object | [slide75_gf_mutable_wrong.py](extras/slide75_gf_mutable_wrong.py)<br>[slide75_gf_mutable_fixed.py](extras/slide75_gf_mutable_fixed.py) |
| 76 | Sort a list of objects with key= | [slide76_gf_sort.py](extras/slide76_gf_sort.py) |

### Try it yourself: answers

The tasks and the explanations are on the [Try it yourself page](try-it-yourself).

| Slide | What it shows | File |
|---|---|---|
| 86 | One possible answer for the carinderia menu | [slide86_answer_1.py](try-it-yourself/slide86_answer_1.py) |
| 87 | a, b and c: which are the same object? | [slide87_answer_3.py](try-it-yourself/slide87_answer_3.py) |
