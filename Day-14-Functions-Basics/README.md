# Day 14 - Functions Basics

> **Phase 2 - Data Structures & Functions** · ⏱️ ~60 min · Level: 🟢 Beginner

[⬅️ Day 13 - Comprehensions](../Day-13-Comprehensions/README.md) · [🏠 Course Home](../README.md) · [Day 15 - Function Arguments ➡️](../Day-15-Function-Arguments/README.md)

---

## 🎯 What you'll learn today

- Why functions exist: **reuse**, **readability** and **testing**
- How to **define** a function with `def` and **call** it
- The difference between **parameters** and **arguments**
- How `return` works, and why **returning is not printing**
- Returning several values, returning early, and the hidden `return None`
- Writing **docstrings** and reading them with `help()`
- Building programs from small functions that call each other

> 📝 From today on, exercises are **functions** for you to fill in. It's how
> real Python code is organised, and it lets the self-check test your code properly.

---

## 📖 Lesson

### 1. Why functions?

A **function** is a named block of code that does one job. You write it once and
**call** it whenever you need it. You've been calling functions since Day 1:
`print()`, `len()`, `input()`, `sorted()`. Today you write your own.

Without functions, you copy and paste code. Every copy is a place for a bug to
hide. The principle is called **DRY: Don't Repeat Yourself**.

### 2. Defining and calling a function

```python
def say_hello():                # 1. "def", a name, parentheses, a colon
    print("Hello!")             # 2. the indented BODY runs when called
    print("Welcome to Day 14")

say_hello()                     # 3. CALL it by name, with parentheses
say_hello()                     #    ...as many times as you like
```

- Defining a function does **not** run it. It only *creates* it.
- The body is everything **indented** under the `def` line.
- Function names follow variable rules: lowercase with underscores (`calculate_total`).
  Make them **verbs** that describe what the function does.

### 3. Parameters and arguments

```python
def greet(name):                # `name` is a PARAMETER (a placeholder)
    print(f"Hello, {name}!")

greet("Ana")                    # "Ana" is an ARGUMENT (the actual value)
greet("Ben")

def rectangle_area(width, height):     # several parameters, separated by commas
    print(width * height)

rectangle_area(3, 4)            # 12 - arguments match parameters by POSITION
```

Calling with the wrong number of arguments is an error:
`greet()` gives `TypeError: greet() missing 1 required positional argument: 'name'`.

### 4. `return`: sending a value back

`print` **shows** a value on the screen. `return` **hands it back** to the code that
called the function, so you can store it, combine it or pass it on.

```python
def add(a, b):
    return a + b                # hand the result back

total = add(2, 3)               # total is 5
print(add(10, add(1, 1)))       # 12 - results can feed into other calls
```

```python
def add_and_print(a, b):
    print(a + b)                # shows 5, but returns nothing...

result = add_and_print(2, 3)
print(result)                   # None
```

A function **without** `return` (or with a bare `return`) returns **`None`**.

`return` **ends the function immediately**. That's handy for "early exits":

```python
def safe_divide(a, b):
    if b == 0:
        return None             # stop here - nothing below runs
    return a / b
```

Return **several values** by separating them with commas. Python packs them into a
tuple, which you can unpack (Day 10):

```python
def min_and_max(numbers):
    return min(numbers), max(numbers)

low, high = min_and_max([4, 1, 9])     # low = 1, high = 9
```

### 5. Docstrings

A **docstring** is a string in triple quotes on the first line of the body. It
explains what the function does, its parameters and what it returns:

```python
def bmi(weight_kg, height_m):
    """Return the body-mass index for a weight in kg and a height in metres.

    >>> round(bmi(70, 1.75), 1)
    22.9
    """
    return weight_kg / height_m ** 2

help(bmi)                 # shows the docstring
print(bmi.__doc__)        # the raw docstring text
```

Editors show docstrings when you hover over a function, so write them for every
function other people (including future you) will use.

### 6. Functions as building blocks

Good functions are **small** and do **one thing**. Bigger tasks are built by
combining them:

```python
def subtotal(prices):
    return sum(prices)

def apply_discount(amount, percent):
    return amount * (1 - percent / 100)

def add_tax(amount, rate=0.2):   # default values: more on Day 15
    return amount * (1 + rate)

def checkout(prices):
    return round(add_tax(apply_discount(subtotal(prices), 10)), 2)

print(checkout([10, 20, 30]))    # 64.8
```

Each piece can be understood, tested and fixed on its own.

### 7. Local variables

Variables created inside a function are **local**. They exist only while the
function runs and are invisible outside it:

```python
def make_greeting(name):
    message = f"Hi {name}"      # local variable
    return message

make_greeting("Ana")
# print(message)                # NameError: name 'message' is not defined
```

That's a good thing: functions can't accidentally overwrite each other's variables.
Day 16 covers scope in depth.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `say_hello` without `()` | Nothing runs. It's just a reference to the function. | Call it: `say_hello()` |
| Using `print` when you meant `return` | The caller gets `None` | `return` the value. Let the caller decide whether to print. |
| Code after `return` in the same block | It never runs ("unreachable code") | Put the code before the `return` |
| Calling a function **before** its `def` line runs | `NameError` | Define functions near the top, then call them |
| Forgetting to indent the body | `IndentationError: expected an indented block` | Indent the body with 4 spaces |
| Wrong number of arguments | `TypeError: ... missing 1 required positional argument` | Match the parameters, or add defaults (Day 15) |
| Naming a function `list`, `sum`, `max`... | You hide the built-in for the rest of the file | Pick a descriptive name like `total_price` |

---

## 🧠 Pro Corner

**`def` is an executable statement.** When Python reaches a `def`, it compiles nothing
new. The body was already compiled to a **code object**. `def` wraps that code object
in a fresh **function object** and binds it to the name. That's why you can define
functions inside `if` blocks or loops, and why redefining a function simply rebinds
the name.

**Functions are first-class objects.** They can be assigned, stored in data structures,
passed as arguments and returned from other functions:

```python
def shout(text):
    return text.upper()

speak = shout                         # no call, just another name
actions = {"loud": shout, "quiet": str.lower}
print(actions["loud"]("hi"))          # HI
print(sorted(["b", "A", "c"], key=str.lower))   # passing a function as an argument
```

This idea powers callbacks, `sorted(key=...)`, decorators (Day 28) and much more.

**Introspection.** Function objects carry metadata:

```python
shout.__name__           # 'shout'
shout.__doc__            # the docstring (or None)
shout.__code__.co_varnames   # ('text',) - local variable names
shout.__defaults__       # default values (Day 15)
```

**Implicit `return None`.** Every function ends with an invisible `return None`.
`dis.dis(func)` shows `RETURN_CONST None` on 3.12+, or `LOAD_CONST None` plus
`RETURN_VALUE` on older versions.

**Placeholders.** `pass` and `...` (Ellipsis) both create a valid empty body. Many
developers use `...` in stubs and abstract interfaces, and `pass` for "intentionally
does nothing".

**Pure functions** (same input, same output, no side effects like printing or
modifying arguments) are the easiest to test, reuse, cache (`functools.lru_cache`,
Day 18) and reason about. Push side effects (I/O, printing) to the edges of your
program and keep the core logic pure.

**Docstring conventions.** PEP 257 defines the basics: a one-line summary in the
imperative mood ("Return...", not "Returns..."), then a blank line, then details. Teams
often use the Google or NumPy style for documenting parameters. The `>>>` examples in
a docstring can be run as tests with `python -m doctest file.py` (Day 41).

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | `greet(name)` | 🟢 |
| 2 | `rectangle_area(width, height)` | 🟢 |
| 3 | `is_even(number)` | 🟢 |
| 4 | `celsius_to_fahrenheit(celsius)` | 🟢 |
| 5 | `letter_grade(score)` | 🟡 |
| 6 | `min_max(numbers)` (no built-ins!) | 🟡 |
| 7 | `is_palindrome(text)` | 🟡 |
| 8 | `apply_n_times(func, value, n)` | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What's the difference between a parameter and an argument?</b></summary>

A **parameter** is the name in the function definition (`def greet(name)`). An
**argument** is the actual value passed when calling it (`greet("Ana")`). At call
time, each argument is bound to its parameter.
</details>

<details>
<summary><b>Q2. What does a function return if it has no <code>return</code> statement?</b></summary>

`None`. Every Python function implicitly ends with `return None`.
</details>

<details>
<summary><b>Q3. What does "functions are first-class objects" mean?</b></summary>

Functions are values like any other. They can be assigned to variables, stored in
lists and dicts, passed as arguments, returned from other functions and given
attributes. This enables callbacks, higher-order functions and decorators.
</details>

<details>
<summary><b>Q4. How can a function return multiple values?</b></summary>

By returning a tuple, usually written without parentheses: `return a, b`. The caller
can unpack it: `x, y = func()`. For more than 2-3 values, a named tuple or dataclass
(Day 37) makes the result self-documenting.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can define a function with parameters and call it with arguments
- [ ] I can explain the difference between `print` and `return`
- [ ] I know that a function without `return` gives back `None`
- [ ] I can write a docstring and view it with `help()`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved `apply_n_times` and understand passing functions as values

---

## 📚 Further reading

- [Tutorial - Defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Tutorial - Documentation strings](https://docs.python.org/3/tutorial/controlflow.html#documentation-strings)
- [PEP 257 - Docstring conventions](https://peps.python.org/pep-0257/)
- [Language reference - Function definitions](https://docs.python.org/3/reference/compound_stmts.html#function-definitions)

---

[⬅️ Day 13](../Day-13-Comprehensions/README.md) · [🏠 Course Home](../README.md) · [Day 15 ➡️](../Day-15-Function-Arguments/README.md)
