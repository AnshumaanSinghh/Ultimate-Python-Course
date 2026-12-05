# Day 02 - Variables & Data Types

> **Phase 1 - Foundations** · ⏱️ ~60 min · Level: 🟢 Beginner

[⬅️ Day 01 - Introduction & Setup](../Day-01-Introduction-and-Setup/README.md) · [🏠 Course Home](../README.md) · [Day 03 - Operators ➡️](../Day-03-Operators/README.md)

---

## 🎯 What you'll learn today

- What a **variable** is and how assignment with `=` works
- The rules (and conventions) for naming variables
- Python's core data types: `int`, `float`, `str`, `bool` and `None`
- How to check a value's type with `type()`
- What **dynamic typing** means
- How to **convert** between types with `int()`, `float()`, `str()` and `bool()`

---

## 📖 Lesson

### 1. What is a variable?

A variable is a **name that refers to a value**. Think of it as a sticky label you
put on a box. The box holds the data, and the label lets you find it again.

```python
age = 25
print(age)
```

```
25
```

The `=` sign means **"assign"**, not "equals". Read `age = 25` as
*"let the name `age` refer to the value 25"*. Python evaluates the **right side
first**, then attaches the name on the left to the result:

```python
minutes = 3 * 60       # Python computes 180 first, then names it "minutes"
print(minutes)         # 180
```

### 2. Reassigning variables

A variable can be pointed at a new value at any time. The old value is forgotten:

```python
score = 10
score = score + 5      # right side first: 10 + 5 = 15, then score refers to 15
print(score)           # 15
```

You can assign several variables in one line:

```python
x, y, z = 1, 2, 3      # x = 1, y = 2, z = 3
a = b = 0              # both a and b refer to 0
```

### 3. Naming rules and conventions

**Rules** (break them and you get a `SyntaxError`):

- Use only letters, digits and underscores: `user_name`, `level2`
- Don't start with a digit: `2nd_place` is invalid
- Don't use Python **keywords** such as `if`, `for`, `class`, `True`, `None`
- Names are **case-sensitive**: `age`, `Age` and `AGE` are three different variables

**Conventions** (PEP 8, Python's style guide):

| Style | Used for | Example |
|-------|----------|---------|
| `snake_case` | variables | `total_price`, `first_name` |
| `UPPER_SNAKE_CASE` | constants (values that shouldn't change) | `MAX_SPEED`, `PI` |
| `PascalCase` | class names (Day 31) | `BankAccount` |

Choose **descriptive** names: `temperature_celsius` beats `t`, and `x` is only
fine for maths or very short loops.

### 4. The core data types

| Type | Name | Examples | Used for |
|------|------|----------|----------|
| `int` | integer | `42`, `-7`, `0`, `1_000_000` | whole numbers, counting |
| `float` | floating-point number | `3.14`, `-0.5`, `2.0`, `1e6` | decimals, measurements |
| `str` | string | `"hello"`, `'Python'`, `""` | text |
| `bool` | boolean | `True`, `False` | yes/no, on/off |
| `NoneType` | none | `None` | "no value yet" / "nothing" |

```python
count = 42             # int
price = 19.99          # float
name = "Ada"           # str
is_active = True       # bool  (capital T!)
middle_name = None     # None  (capital N!)
```

Use `type()` to ask Python what type a value is:

```python
print(type(42))        # <class 'int'>
print(type(19.99))     # <class 'float'>
print(type("Ada"))     # <class 'str'>
print(type(True))      # <class 'bool'>
print(type(None))      # <class 'NoneType'>
```

> 💡 `1_000_000` is the same as `1000000`. Underscores make big numbers readable.

### 5. Dynamic typing

In languages like Java or C you must declare a variable's type. In Python the
**value** has a type, but the **name** doesn't. The same name can refer to
different types over time:

```python
thing = 10            # thing refers to an int
thing = "ten"         # now it refers to a str - totally allowed
```

This is called **dynamic typing**. It's flexible, but it means *you* need to keep
track of what your variables hold. (Day 39 shows how type hints help.)

### 6. Type conversion (casting)

Each type name is also a function that converts values:

```python
int("42")       # 42        text -> whole number
float("3.5")    # 3.5       text -> decimal
str(100)        # "100"     number -> text
int(9.99)       # 9         float -> int TRUNCATES (chops off the decimals)
round(9.99)     # 10        use round() to round instead
float(7)        # 7.0
bool(0)         # False
bool("hi")      # True
```

Conversions that don't make sense raise a `ValueError`:

```python
int("hello")    # ValueError: invalid literal for int() with base 10: 'hello'
int("3.5")      # ValueError too! Convert to float first: int(float("3.5")) -> 3
```

`bool()` follows simple rules. **Empty or zero values are `False`**, and everything
else is `True`:

| `False` | `True` |
|---------|--------|
| `0`, `0.0`, `""`, `None` | `1`, `-5`, `0.1`, `"0"`, `" "`, `"False"` |

> ⚠️ `bool("False")` is `True`. It's a non-empty string!

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `2nd_place = "silver"` | `SyntaxError: invalid decimal literal` | Names can't start with a digit: `second_place` |
| `my-score = 10` | `SyntaxError` (Python sees `my minus score`) | Use underscores: `my_score` |
| `class = "Python"` | `SyntaxError: invalid syntax` | `class` is a keyword. Use `class_name`. |
| `print(Name)` after `name = "Ada"` | `NameError: name 'Name' is not defined` | Names are case-sensitive |
| `"Age: " + 25` | `TypeError: can only concatenate str (not "int") to str` | Convert first: `"Age: " + str(25)` (or use f-strings, Day 5) |
| `true`, `none` | `NameError` | It's `True`, `False`, `None` with capitals |
| `int("3.7")` | `ValueError` | `int(float("3.7"))` (truncates) or `round(float("3.7"))` |
| Using `str`, `list`, `type` as variable names | Works, but hides the built-in function | Pick another name: `text`, `items`, `kind` |

---

## 🧠 Pro Corner

**Names point to objects; they are not boxes.** In Python *everything* is an
object living on the heap, and a variable is just a reference to it. `b = a` does
**not** copy anything. Both names now refer to the same object. `id(obj)` returns
the object's identity (in CPython, its memory address), and `a is b` compares
identities, while `a == b` compares values.

**Small-integer cache.** CPython pre-creates the integers **-5 to 256** at
start-up and reuses them, so `int("100") is int("100")` is `True` while
`int("1000") is int("1000")` is `False`. Strings that look like identifiers are
often **interned** too, and `sys.intern()` lets you intern strings yourself (useful
when you store millions of repeated keys). These are **implementation details**.
Never rely on them. Compare values with `==`, and use `is` only for singletons
like `None`.

> ⚠️ Trap: `a = 1000; b = 1000; a is b` can be `True` in a script. The compiler
> stores equal constants from the same code block only once. Results also differ
> between the REPL and a file, and between Python versions.

**Integers have arbitrary precision.** There's no overflow: `2 ** 1000` just works.
Internally CPython stores big ints as arrays of 30-bit "digits". That's why
`sys.getsizeof(1)` is 28 bytes on 64-bit builds and grows with the number's size.
Since Python 3.11, converting huge ints to strings is capped at 4300 digits by
default (`sys.set_int_max_str_digits`) to prevent denial-of-service attacks.

**Floats are IEEE-754 doubles** (64-bit binary). Most decimals can't be stored
exactly, so `0.1 + 0.2 == 0.30000000000000004`. For money, use
`decimal.Decimal("0.10")` (built from **strings**, never from floats) or work in
integer cents. For exact ratios use `fractions.Fraction(1, 3)`. Compare floats
with `math.isclose(a, b)`. `sys.float_info` shows the limits, and
`float("inf")` / `float("nan")` exist (and `nan != nan`!).

**`bool` is a subclass of `int`.** `True == 1`, `False == 0`, and `True + True == 2`.
This is why `sum(flags)` counts the `True` values in a sequence, and also why
`isinstance(True, int)` is `True`. Watch for that in type checks.

**`None` is a singleton.** There is exactly one `None` object, which is why the
idiom is `if x is None:` rather than `== None`. A class can override `==`, but it
can't override `is`.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), write your code under each exercise, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | All about you (create variables of 4 types) | 🟢 |
| 2 | Type detective | 🟢 |
| 3 | Text to number | 🟢 |
| 4 | Fix the variable names | 🟢 |
| 5 | Swap two variables | 🟡 |
| 6 | Truncate vs round | 🟡 |
| 7 | Nothing yet (`None` and `bool`) | 🟡 |
| 8 | Exact money maths | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. Is Python statically or dynamically typed? Strongly or weakly?</b></summary>

**Dynamically** typed: types belong to values, not names, and are checked at
runtime. **Strongly** typed: Python won't silently convert between unrelated
types, so `"1" + 1` raises `TypeError` instead of guessing (unlike JavaScript,
which gives `"11"`).
</details>

<details>
<summary><b>Q2. What is the difference between <code>==</code> and <code>is</code>?</b></summary>

`==` checks whether two values are **equal** (it calls `__eq__`). `is` checks
whether two names refer to the **same object** (identical `id()`). Use `is` only
for singletons such as `None`, `True` and `False`.
</details>

<details>
<summary><b>Q3. Why does <code>0.1 + 0.2 != 0.3</code>?</b></summary>

Floats are stored in binary (IEEE-754). 0.1 and 0.2 have no exact binary
representation, so tiny rounding errors appear. Use `math.isclose()` to compare
floats, or `decimal.Decimal` when you need exact decimal arithmetic (money).
</details>

<details>
<summary><b>Q4. What does <code>int(-3.7)</code> return, and why?</b></summary>

`-3`. `int()` **truncates toward zero**. It doesn't round, and it doesn't floor.
`math.floor(-3.7)` is `-4`, and `round(-3.7)` is `-4`.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can explain what `=` does in my own words
- [ ] I know the naming rules and the `snake_case` convention
- [ ] I can name the 5 core types and check a type with `type()`
- [ ] I can convert between `str`, `int`, `float` and `bool`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I can explain the small-int cache and why `0.1 + 0.2 != 0.3`

---

## 📚 Further reading

- [Built-in types (numbers, strings, booleans)](https://docs.python.org/3/library/stdtypes.html)
- [Floating-point arithmetic: issues and limitations](https://docs.python.org/3/tutorial/floatingpoint.html)
- [The `decimal` module](https://docs.python.org/3/library/decimal.html)
- [PEP 8 - Naming conventions](https://peps.python.org/pep-0008/#naming-conventions)
- [Python data model: objects, values and types](https://docs.python.org/3/reference/datamodel.html#objects-values-and-types)

---

[⬅️ Day 01](../Day-01-Introduction-and-Setup/README.md) · [🏠 Course Home](../README.md) · [Day 03 ➡️](../Day-03-Operators/README.md)
