# Day 16 - Scope & Closures

> **Phase 2 - Data Structures & Functions** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 15 - Function Arguments](../Day-15-Function-Arguments/README.md) · [🏠 Course Home](../README.md) · [Day 17 - Lambda & Functional Tools ➡️](../Day-17-Lambda-and-Functional-Tools/README.md)

---

## 🎯 What you'll learn today

- What **scope** is and why a variable inside a function is invisible outside it
- The **LEGB rule**: how Python looks up a name (Local, Enclosing, Global, Built-in)
- When (and when *not*) to use the `global` and `nonlocal` keywords
- That functions are **first-class objects**: you can store them, pass them and return them
- How to write **closures**: functions that remember values from where they were created
- Practical closure patterns: counters, configurable functions and simple caches

---

## 📖 Lesson

### 1. What is scope?

**Scope** is the region of your code where a name (a variable, a function) can be
seen. Think of a house: things in your bedroom (a function) are private to that
room, while things in the hallway (the module) can be seen from every room.

```python
def make_tea():
    water = "hot"          # 'water' is LOCAL to make_tea
    print("Tea with", water, "water")

make_tea()
print(water)               # NameError: name 'water' is not defined
```

```
Tea with hot water
NameError: name 'water' is not defined
```

Each time a function is **called**, Python creates a fresh, private set of local
names. When the function returns, those locals disappear.

### 2. The LEGB rule

When Python sees a name, it searches four scopes **in this order** and stops at the
first match:

| Letter | Scope | Example |
|--------|-------|---------|
| **L** | **Local**: names assigned inside the current function | `x = 1` inside `def f():` |
| **E** | **Enclosing**: locals of any outer function(s) | `x` in the outer function of a nested one |
| **G** | **Global**: names assigned at the top level of the module (file) | `x = 1` at the top of `lesson.py` |
| **B** | **Built-in**: names Python provides | `print`, `len`, `range` |

```python
x = "global"

def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print(x)           # local wins
    inner()

outer()                    # local
```

> 💡 Because built-ins come last, you can **shadow** them by accident:
> `list = [1, 2]` hides the built-in `list()` for the rest of the file. Avoid it!

### 3. Reading vs assigning: the `global` keyword

A function can **read** a global variable freely. But **assigning** to a name
inside a function makes it *local* to that function unless you say otherwise:

```python
count = 0

def increment():
    global count           # "count means the GLOBAL count"
    count += 1

increment()
increment()
print(count)               # 2
```

Without `global`, `count += 1` raises `UnboundLocalError`: Python decided `count`
is local (because it's assigned) but it has no value yet.

> ⚠️ Use `global` sparingly. Functions that change globals are hard to test and
> reason about. Prefer **parameters in, return values out**.

### 4. Nested functions and `nonlocal`

You can define a function **inside** another function. The inner function can read
the outer function's variables. To *reassign* one of them, use `nonlocal`:

```python
def countdown(start):
    current = start
    def tick():
        nonlocal current   # "current lives in the ENCLOSING function"
        current -= 1
        return current
    print(tick(), tick(), tick())

countdown(5)               # 4 3 2
```

### 5. Functions are first-class objects

In Python a function is a value, just like a number or a string. You can:

```python
def shout(text):
    return text.upper() + "!"

yell = shout               # store it in another variable (no parentheses!)
print(yell("hi"))          # HI!

def apply(func, value):    # pass it as an argument
    return func(value)

print(apply(len, "hello")) # 5
```

`shout` *is* the function. `shout("hi")` *calls* it.

### 6. Closures

A **closure** is an inner function that **remembers** variables from the enclosing
function, even after the outer function has finished running.

```python
def make_multiplier(factor):
    def multiply(number):
        return number * factor     # 'factor' comes from the enclosing scope
    return multiply                # return the function itself, not a call

double = make_multiplier(2)
triple = make_multiplier(3)
print(double(10), triple(10))      # 20 30
```

`make_multiplier` has already returned, yet `double` still knows `factor` is `2`.
Each call to `make_multiplier` creates a **new** closure with its own `factor`.

A closure with `nonlocal` can even keep **private state**:

```python
def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter

clicks = make_counter()
print(clicks(), clicks(), clicks())   # 1 2 3
```

Nobody outside can touch `count` directly. Only `clicks()` can change it.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Assigning to a global inside a function without `global` | `UnboundLocalError: cannot access local variable 'x'...` | Return the new value instead, or (rarely) declare `global x`. |
| Expecting a function's local variable to exist after it returns | `NameError` | `return` the value and store it: `result = f()`. |
| Naming a variable `list`, `str`, `sum`, `input`... | Later `list(...)` fails with `TypeError: 'list' object is not callable` | Use descriptive names like `numbers`, `total`. |
| Returning `inner()` instead of `inner` from a factory | You get the *result* of one call, not a reusable function | Return the function object: `return inner`. |
| Creating closures in a loop: `[lambda: i for i in range(3)]` | Every function returns `2` (the last value) | Bind the value now: `lambda i=i: i` (see Pro Corner). |
| Using `nonlocal` for a name that only exists globally | `SyntaxError: no binding for nonlocal 'x' found` | `nonlocal` is only for **enclosing function** variables. |

---

## 🧠 Pro Corner

**Scope is decided at compile time.** When CPython compiles a function it scans the
whole body: any name that is *assigned* anywhere in the function is local for the
**entire** function. That's why this fails even though the print comes first:

```python
x = 10
def f():
    print(x)   # UnboundLocalError - x is local because of the next line
    x = 5
```

You can inspect the compiler's decisions: `f.__code__.co_varnames` (locals),
`co_freevars` (names captured from enclosing scopes) and `co_cellvars` (locals that
inner functions capture).

**Cells and `__closure__`.** A captured variable isn't copied into the inner
function. Both functions share a **cell** object that points to the current value:

```python
def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter

c = make_counter()
c(); c()
print(c.__code__.co_freevars)            # ('count',)
print(c.__closure__[0].cell_contents)    # 2
```

The bytecode uses `LOAD_DEREF` / `STORE_DEREF` for cell variables instead of
`LOAD_FAST`. Run `dis.dis(c)` to see it.

**The late-binding trap.** Closures capture *variables*, not *values*. The value is
looked up when the inner function **runs**:

```python
funcs = [lambda: i for i in range(3)]
print([f() for f in funcs])        # [2, 2, 2]  - all share the final i
funcs = [lambda i=i: i for i in range(3)]
print([f() for f in funcs])        # [0, 1, 2]  - default args are evaluated at definition time
```

`functools.partial(func, i)` is another clean fix.

**Closures vs classes.** A closure with `nonlocal` state is a lightweight object with
a single method. When you need several operations on the same state, or want the
state to be inspectable, a class (Day 31) is clearer. Closures are the foundation
of **decorators** (Day 28), so understand them well now.

**Comprehension scope.** Since Python 3, list/dict/set comprehensions have their own
scope, so the loop variable doesn't leak. In 3.12+ comprehensions are inlined
(PEP 709) for speed, but they still behave as if they had their own scope.

**`globals()` and `locals()`** return the current namespace dictionaries. Writing to
`globals()` works. Writing to `locals()` inside a function does **not** reliably
change local variables (PEP 667 made the semantics explicit in 3.13).

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Fix the scope bug (`add_tax`) | 🟢 |
| 2 | Global counter without `global` (`next_ticket`) | 🟢 |
| 3 | Make a greeter (closure factory) | 🟢 |
| 4 | Make a power function | 🟢 |
| 5 | Running average with `nonlocal` | 🟡 |
| 6 | Bank account with private balance | 🟡 |
| 7 | Fix the late-binding bug | 🔴 |
| 8 | A memoizing closure (`make_cached`) | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What does LEGB stand for?</b></summary>

Local, Enclosing, Global, Built-in: the order in which Python resolves a name.
The first scope that contains the name wins.
</details>

<details>
<summary><b>Q2. What is a closure?</b></summary>

A function object that remembers variables from the scope in which it was defined,
even after that scope has finished executing. In CPython the remembered variables
live in **cell** objects stored in the function's `__closure__` attribute.
</details>

<details>
<summary><b>Q3. What's the difference between <code>global</code> and <code>nonlocal</code>?</b></summary>

`global x` makes assignments to `x` target the module-level variable. `nonlocal x`
makes them target the nearest **enclosing function's** variable. `nonlocal` can't
refer to globals and requires the name to already exist in an enclosing function.
</details>

<details>
<summary><b>Q4. Why does <code>[lambda: i for i in range(3)]</code> produce functions that all return 2?</b></summary>

Closures use late binding: `i` is looked up when the lambda is *called*, and by then
the loop has finished with `i == 2`. Fix it with a default argument (`lambda i=i: i`)
or `functools.partial`, which evaluate the value immediately.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can explain the LEGB rule in my own words
- [ ] I know why `UnboundLocalError` happens and how to avoid it
- [ ] I can pass a function as an argument and return one from a function
- [ ] I can write a closure that remembers a value and one that keeps state with `nonlocal`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges and inspected `__closure__` myself

---

## 📚 Further reading

- [Python tutorial - Scopes and namespaces](https://docs.python.org/3/tutorial/classes.html#python-scopes-and-namespaces)
- [Execution model - Naming and binding](https://docs.python.org/3/reference/executionmodel.html#naming-and-binding)
- [The `global` statement](https://docs.python.org/3/reference/simple_stmts.html#the-global-statement) and [the `nonlocal` statement](https://docs.python.org/3/reference/simple_stmts.html#the-nonlocal-statement)
- [PEP 3104 - Access to names in outer scopes (`nonlocal`)](https://peps.python.org/pep-3104/)
- [Programming FAQ - Why do lambdas defined in a loop all return the same result?](https://docs.python.org/3/faq/programming.html#why-do-lambdas-defined-in-a-loop-with-different-values-all-return-the-same-result)

---

[⬅️ Day 15](../Day-15-Function-Arguments/README.md) · [🏠 Course Home](../README.md) · [Day 17 ➡️](../Day-17-Lambda-and-Functional-Tools/README.md)
