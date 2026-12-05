# Day 06 - Conditionals

> **Phase 1 - Foundations** · ⏱️ ~60 min · Level: 🟢 Beginner

[⬅️ Day 05 - String Formatting & Input](../Day-05-String-Formatting-and-Input/README.md) · [🏠 Course Home](../README.md) · [Day 07 - While Loops ➡️](../Day-07-While-Loops/README.md)

---

## 🎯 What you'll learn today

- How to make decisions with `if`, `elif` and `else`
- Why **indentation** matters in Python
- How to combine and nest conditions
- What **truthy** and **falsy** values are
- The one-line **conditional expression** (`x if condition else y`)
- Pattern matching with the `match` statement (Python 3.10+)

---

## 📖 Lesson

### 1. The `if` statement

So far, every line of our programs ran, top to bottom. `if` lets a program
**choose** what to do:

```python
temperature = 32

if temperature > 30:
    print("It's hot!")
    print("Drink some water.")

print("This line always runs.")
```

The structure is:

1. the keyword `if`
2. a **condition** (anything that is true or false)
3. a **colon** `:`
4. an **indented block**: the lines that run only when the condition is true

### 2. Indentation defines blocks

Python uses **indentation** (spaces at the start of a line) to group code. The
standard is **4 spaces**. Every line in a block must be indented the same way:

```python
if True:
    print("inside the block")
    print("still inside")
print("outside - the block ended when the indentation stopped")
```

Other languages use `{ }` for this. In Python the indentation *is* the syntax,
which forces code to look tidy.

### 3. `else` and `elif`

`else` runs when the condition is false. `elif` ("else if") checks another
condition:

```python
score = 83

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(grade)   # B
```

Python checks the conditions **from top to bottom** and runs **only the first**
block whose condition is true. Then it skips the rest. Order matters: if
`score >= 70` came first, a score of 95 would get a "C"!

### 4. Combining and nesting conditions

```python
age = 25
has_ticket = True

# Combining with and / or / not
if age >= 18 and has_ticket:
    print("Welcome to the concert!")

# Nesting: an if inside an if
if age >= 18:
    if has_ticket:
        print("Welcome!")
    else:
        print("Please buy a ticket.")
else:
    print("Sorry, adults only.")
```

Prefer combining (`and`) over deep nesting when you can. Flat code is easier to
read.

### 5. Truthy and falsy values

A condition doesn't have to be a `bool`. Python treats every value as either
**truthy** or **falsy**:

| Falsy (treated as `False`) | Truthy (treated as `True`) |
|----------------------------|----------------------------|
| `False`, `None` | `True` |
| `0`, `0.0` | any other number, like `-1` or `0.5` |
| `""` (empty string) | any non-empty string, even `" "` or `"False"` |
| empty collections: `[]`, `{}`, `()`, `set()` | non-empty collections |

That gives clean idioms:

```python
username = ""
if username:              # same as: if username != "":
    print(f"Hello, {username}!")
else:
    print("Hello, Guest!")
```

### 6. The conditional expression (one-line if)

When you just need to **pick one of two values**:

```python
temperature = 31
weather = "hot" if temperature > 25 else "pleasant"
```

Read it as: *weather is "hot" if the temperature is over 25, else "pleasant"*.
Use it for simple choices, and a full `if` block for anything longer.

### 7. The `match` statement (Python 3.10+)

`match` compares one value against several **patterns**:

```python
command = "north"

match command:
    case "n" | "north":           # | means "or"
        message = "You walk north."
    case "s" | "south":
        message = "You walk south."
    case "quit":
        message = "Goodbye!"
    case _:                       # _ matches anything (the default case)
        message = "Unknown command."
```

A `case` can have a **guard** (an extra `if` condition):

```python
match status_code:
    case 200:
        text = "OK"
    case 404:
        text = "Not Found"
    case code if 500 <= code < 600:   # captures the value as `code`, then checks it
        text = "Server error"
    case _:
        text = "Something else"
```

### 8. `pass`: a placeholder

A block can't be empty. Use `pass` when you need a block that does nothing (yet):

```python
if score > 100:
    pass   # TODO: handle bonus points later
```

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Forgetting the colon: `if x > 5` | `SyntaxError: expected ':'` | `if x > 5:` |
| Inconsistent indentation | `IndentationError` | Always use 4 spaces. Let your editor insert them. |
| `if x = 5:` | `SyntaxError` | `==` compares, `=` assigns |
| Wrong `elif` order (`>= 70` before `>= 90`) | High scores get the wrong grade | Put the most specific / strictest condition first |
| `if answer == "yes" or "y":` | Always true! | `if answer == "yes" or answer == "y":` or `if answer in ("yes", "y"):` |
| `if is_ready == True:` | Works, but it's un-Pythonic | `if is_ready:` |
| `if value == None:` | Works, but can be fooled by custom `__eq__` | `if value is None:` |
| Using `match` on Python 3.9 or older | `SyntaxError` | Upgrade to 3.10+, or use `if`/`elif` |
| `case x:` intended as "compare with variable x" | Captures **anything** into `x` | Use dotted names (`case Color.RED:`) or a guard (`case v if v == x:`) |

---

## 🧠 Pro Corner

**Truthiness is a protocol.** `if obj:` calls `bool(obj)`, which tries
`obj.__bool__()` first, then `obj.__len__() != 0`, and finally defaults to `True`.
Your own classes (Day 35) can define either method. Note that `numpy` arrays raise
an error for `if array:` because "is it true?" is ambiguous for many elements.

**`match` is structural pattern matching, not a switch.** Patterns can
destructure sequences, mappings and objects (PEP 634/636):

```python
match point:
    case (0, 0):            print("origin")
    case (x, 0):            print(f"on the x-axis at {x}")
    case {"type": "circle", "radius": r}: print(f"circle r={r}")
    case Point(x=0, y=y):   print(f"on the y-axis at {y}")
    case [first, *rest]:    print(f"list starting with {first}")
```

Gotchas: a bare name in a case is a **capture pattern** (it matches anything and
binds the value). Only dotted names like `Color.RED` are compared as constants.
`case str():` matches by type. `match` does **not** fall through, and there is no
`break`. Cases are tried in order, so put specific patterns first.

**Guard clauses beat arrow code.** Deeply nested `if`s form an arrow shape (`>`).
Inside functions (Day 14), return early for invalid cases so the "happy path" stays
un-indented:

```python
def ship(order):
    if order is None:
        return "no order"
    if not order.paid:
        return "unpaid"
    return "shipped"   # main logic at the lowest indentation level
```

**Dictionary dispatch.** Long `if`/`elif` chains that map values to actions are
often cleaner as a dict lookup: `handlers.get(command, unknown)()` (Day 11).

**Conditional expressions are lazy.** In `a if cond else b`, only one of `a` and
`b` is evaluated, so `x / y if y else 0` is safe. Don't nest them
(`a if c1 else b if c2 else c`). That's legal, but hard to read.

**The bytecode.** An `if` compiles to a conditional jump (`POP_JUMP_IF_FALSE` and
friends). Order your `elif` chain so the most common case comes first if it's in a
hot loop. Readability usually matters far more, though.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), write your code under each exercise, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Positive, negative or zero | 🟢 |
| 2 | Even or odd | 🟢 |
| 3 | Letter grades | 🟢 |
| 4 | Guest greeting (truthiness + one-line if) | 🟢 |
| 5 | Leap year with `if` / `elif` | 🟡 |
| 6 | Cinema ticket price | 🟡 |
| 7 | Text adventure with `match` | 🟡 |
| 8 | HTTP status categories with guards | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. Which values are falsy in Python?</b></summary>

`False`, `None`, numeric zeros (`0`, `0.0`, `0j`, `Decimal(0)`, `Fraction(0)`),
empty sequences and collections (`""`, `[]`, `()`, `{}`, `set()`, `range(0)`), and
objects whose `__bool__` returns `False` or whose `__len__` returns `0`.
</details>

<details>
<summary><b>Q2. How is <code>match</code> different from a C/Java <code>switch</code>?</b></summary>

`match` does structural pattern matching. It can destructure tuples, lists, dicts
and objects, bind variables, use guards, and match by type. It never falls
through, so there's no `break`. A bare name captures rather than compares.
</details>

<details>
<summary><b>Q3. What is the difference between <code>if x:</code> and <code>if x is not None:</code>?</b></summary>

`if x:` is false for **any** falsy value (`0`, `""`, `[]`, `None`...).
`if x is not None:` is false **only** for `None`. Use the explicit form when `0`
or an empty string are valid values.
</details>

<details>
<summary><b>Q4. Does Python have a ternary operator?</b></summary>

Yes, the conditional expression `value_if_true if condition else value_if_false`.
Only the chosen branch is evaluated.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can write `if` / `elif` / `else` blocks with correct indentation
- [ ] I understand why the order of `elif` conditions matters
- [ ] I can list the falsy values
- [ ] I can write a one-line conditional expression
- [ ] I can write a `match` statement with `|` and `_`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I can explain capture patterns vs value patterns in `match`

---

## 📚 Further reading

- [`if` statements (tutorial)](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
- [`match` statements (tutorial)](https://docs.python.org/3/tutorial/controlflow.html#match-statements)
- [Truth value testing](https://docs.python.org/3/library/stdtypes.html#truth-value-testing)
- [PEP 636 - Structural pattern matching tutorial](https://peps.python.org/pep-0636/)
- [Conditional expressions](https://docs.python.org/3/reference/expressions.html#conditional-expressions)

---

[⬅️ Day 05](../Day-05-String-Formatting-and-Input/README.md) · [🏠 Course Home](../README.md) · [Day 07 ➡️](../Day-07-While-Loops/README.md)
