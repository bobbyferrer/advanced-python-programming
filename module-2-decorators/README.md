# Module 2: Decorators

Every runnable example from the Module 2 slides, grouped by topic. The number in each file name is the slide number.
Open a terminal in a topic folder and run a file, for example:

```
python slide10_ca_example.py      # Windows
python3 slide10_ca_example.py     # macOS / Linux
```

Files that end in `_wrong.py` show a common mistake **on purpose**: they crash or print the wrong answer. Run them to see the
problem, then compare with the `_fixed.py` file.

**Exercises**

- [Lab 2: Upgrade the store inventory](lab-2) and [its answers, explained](lab-2/solution)
- [Try it yourself: 3 short tasks](try-it-yourself), each with an explained answer

### Start here

| Slide | What it shows | File |
|---|---|---|
| 5 | By the end, your Product class will look like this | [slide05_big_picture.py](start-here/slide05_big_picture.py) |

### Topic 1: Creating and Accessing Static Attributes

| Slide | What it shows | File |
|---|---|---|
| 10 | A shared VAT rate and a product counter | [slide10_ca_example.py](topic-01-static-attributes/slide10_ca_example.py) |
| 11 | Five ways to create and read a static attribute | [slide11_sa_access.py](topic-01-static-attributes/slide11_sa_access.py) |
| 12 | How Python finds egg.VAT_RATE | [slide12_ca_lookup.py](topic-01-static-attributes/slide12_ca_lookup.py) |
| 14 | Changing a class attribute through self | [slide14_ca_mistake_1_wrong.py](topic-01-static-attributes/slide14_ca_mistake_1_wrong.py)<br>[slide14_ca_mistake_1_fixed.py](topic-01-static-attributes/slide14_ca_mistake_1_fixed.py) |
| 15 | A list as a class attribute is shared by everyone | [slide15_ca_mistake_2_wrong.py](topic-01-static-attributes/slide15_ca_mistake_2_wrong.py)<br>[slide15_ca_mistake_2_fixed.py](topic-01-static-attributes/slide15_ca_mistake_2_fixed.py) |

### Topic 2: Creating and Accessing Class and Static Methods

| Slide | What it shows | File |
|---|---|---|
| 18 | A decorator that prints a receipt header and footer | [slide18_deco_example.py](topic-02-class-and-static-methods/slide18_deco_example.py) |
| 23 | Make a product from one line of a supplier’s list | [slide23_cm_example_1.py](topic-02-class-and-static-methods/slide23_cm_example_1.py) |
| 25 | Find all of today’s specials at the carinderia | [slide25_cm_example_2.py](topic-02-class-and-static-methods/slide25_cm_example_2.py) |
| 26 | Forgetting cls in a class method | [slide26_cm_mistake_wrong.py](topic-02-class-and-static-methods/slide26_cm_mistake_wrong.py)<br>[slide26_cm_mistake_fixed.py](topic-02-class-and-static-methods/slide26_cm_mistake_fixed.py) |
| 29 | One peso formatter for the whole store | [slide29_sm_example.py](topic-02-class-and-static-methods/slide29_sm_example.py) |
| 30 | Jeepney fare: three tools in one class | [slide30_sm_fare.py](topic-02-class-and-static-methods/slide30_sm_fare.py) |
| 32 | Three ways to call class and static methods | [slide32_cmsm_access.py](topic-02-class-and-static-methods/slide32_cmsm_access.py) |
| 34 | Using self inside a static method | [slide34_sm_mistake_wrong.py](topic-02-class-and-static-methods/slide34_sm_mistake_wrong.py)<br>[slide34_sm_mistake_fixed.py](topic-02-class-and-static-methods/slide34_sm_mistake_fixed.py) |

### Topic 3: Creating Properties and Setter Methods

| Slide | What it shows | File |
|---|---|---|
| 38 | Stock value and “out of stock” as properties | [slide38_prop_example_1.py](topic-03-properties-and-setters/slide38_prop_example_1.py) |
| 39 | Turn one text of ingredients into a clean list | [slide39_prop_example_2.py](topic-03-properties-and-setters/slide39_prop_example_2.py) |
| 40 | Calling a property with () | [slide40_prop_mistake_1_wrong.py](topic-03-properties-and-setters/slide40_prop_mistake_1_wrong.py)<br>[slide40_prop_mistake_1_fixed.py](topic-03-properties-and-setters/slide40_prop_mistake_1_fixed.py) |
| 41 | Assigning to a read-only property | [slide41_prop_mistake_2_wrong.py](topic-03-properties-and-setters/slide41_prop_mistake_2_wrong.py)<br>[slide41_prop_mistake_2_fixed.py](topic-03-properties-and-setters/slide41_prop_mistake_2_fixed.py) |
| 44, 45 | An e-wallet whose balance can never go negative<br>*(the file ends with an error on purpose)* | [slide44_setter_example_1.py](topic-03-properties-and-setters/slide44_setter_example_1.py) |
| 46 | The setter assigns to itself (no underscore) | [slide46_setter_mistake_1_wrong.py](topic-03-properties-and-setters/slide46_setter_mistake_1_wrong.py)<br>[slide46_setter_mistake_1_fixed.py](topic-03-properties-and-setters/slide46_setter_mistake_1_fixed.py) |
| 47 | Giving the setter a different name | [slide47_setter_mistake_2_wrong.py](topic-03-properties-and-setters/slide47_setter_mistake_2_wrong.py)<br>[slide47_setter_mistake_2_fixed.py](topic-03-properties-and-setters/slide47_setter_mistake_2_fixed.py) |

### Extras (self-study)

| Slide | What it shows | File |
|---|---|---|
| 49 | A wrapper without `**kwargs` breaks on qty=6 | [slide49_gx_kwargs_wrong.py](extras/slide49_gx_kwargs_wrong.py)<br>[slide49_gx_kwargs_fixed.py](extras/slide49_gx_kwargs_fixed.py) |
| 50 | A logging decorator, written the right way | [slide50_gx_wraps.py](extras/slide50_gx_wraps.py) |
| 52 | The Product class as a dataclass | [slide52_gx_dc.py](extras/slide52_gx_dc.py) |
| 53 | A list default in a dataclass | [slide53_gx_dc_mistake_wrong.py](extras/slide53_gx_dc_mistake_wrong.py)<br>[slide53_gx_dc_mistake_fixed.py](extras/slide53_gx_dc_mistake_fixed.py) |

### Try it yourself: answers

The tasks and the explanations are on the [Try it yourself page](try-it-yourself).

| Slide | What it shows | File |
|---|---|---|
| 63 | senior_price as a property | [slide63_answer_1.py](try-it-yourself/slide63_answer_1.py) |
| 64 | A barangay clearance request from one line of text | [slide64_answer_2.py](try-it-yourself/slide64_answer_2.py) |
| 65 | A price setter that refuses zero<br>*(the file ends with an error on purpose)* | [slide65_answer_3.py](try-it-yourself/slide65_answer_3.py) |
