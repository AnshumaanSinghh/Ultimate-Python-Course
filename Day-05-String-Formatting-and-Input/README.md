# Day 05 - String Formatting & Input

> **Phase 1 - Foundations** · ⏱️ ~60 min · Level: 🟢 Beginner

[⬅️ Day 04 - Strings](../Day-04-Strings/README.md) · [🏠 Course Home](../README.md) · [Day 06 - Conditionals ➡️](../Day-06-Conditionals/README.md)

---

## 🎯 What you'll learn today

- How to build text from values with **f-strings**
- **Format specifiers**: decimal places, width, alignment, thousands separators, percentages and zero padding
- The `=` debugging shortcut: `f"{x=}"`
- How to read older code that uses `str.format()` and `%`
- How to get keyboard input with `input()` and convert it to numbers
- How to write a small interactive program

---

## 📖 Lesson

### 1. Why we need formatting

Gluing values together with `+` gets messy fast, because every number needs `str()`:

```python
name = "Maya"
age = 28
print("My name is " + name + " and I am " + str(age) + " years old.")
```

### 2. f-strings

Put an `f` before the opening quote and write any variable or expression inside
`{ }`:

```python
print(f"My name is {name} and I am {age} years old.")
print(f"Next year I will be {age + 1}.")
print(f"Shouting: {name.upper()}")
```

```
My name is Maya and I am 28 years old.
Next year I will be 29.
Shouting: MAYA
```

f-strings (short for *formatted string literals*) are the modern, readable and
fastest way to format text. Use them by default.

### 3. Format specifiers

After the value, add a colon `:` and a **format spec** that controls how it looks:

| Spec | Meaning | Example | Result |
|------|---------|---------|--------|
| `.2f` | 2 decimal places | `f"{3.14159:.2f}"` | `3.14` |
| `,` | thousands separator | `f"{1234567:,}"` | `1,234,567` |
| `,.2f` | both | `f"{1234.5:,.2f}"` | `1,234.50` |
| `.1%` | percentage | `f"{0.256:.1%}"` | `25.6%` |
| `05d` | zero-pad to width 5 | `f"{42:05d}"` | `00042` |
| `+` | always show the sign | `f"{7:+}"` | `+7` |
| `e` | scientific notation | `f"{123456:.2e}"` | `1.23e+05` |
| `b` / `x` / `o` | binary / hex / octal | `f"{255:x}"` | `ff` |

### 4. Width and alignment

A number after the colon sets a **minimum width**. `<`, `>` and `^` align left,
right and centre. A character before the arrow is the **fill**:

```python
print(f"[{'left':<10}]")     # [left      ]
print(f"[{'right':>10}]")    # [     right]
print(f"[{'mid':^10}]")      # [   mid    ]
print(f"[{'mid':*^10}]")     # [***mid****]
```

This makes neat tables easy:

```python
print(f"{'Item':<10}{'Qty':>5}{'Price':>10}")
print(f"{'Coffee':<10}{2:>5}{3.5:>10.2f}")
print(f"{'Bagel':<10}{12:>5}{1.25:>10.2f}")
```

```
Item        Qty     Price
Coffee        2      3.50
Bagel        12      1.25
```

> By default, numbers align right and text aligns left.

### 5. The `=` debugging shortcut

Adding `=` after an expression prints the expression **and** its value. It's
great for quick debugging:

```python
total = 42
print(f"{total=}")           # total=42
print(f"{total * 2 = }")     # total * 2 = 84
```

### 6. Older styles you'll see in existing code

```python
"Hello, {}! You are {} years old.".format(name, age)   # str.format()
"Hello, %s! You are %d years old." % (name, age)       # % formatting (very old)
```

Both still work. Recognise them, but write f-strings in new code.

### 7. Getting input from the user

`input()` shows a prompt, waits for the user to press Enter, and **always returns
a string**:

```python
name = input("What is your name? ")
print(f"Nice to meet you, {name}!")
```

To do maths, convert the text first:

```python
age = int(input("How old are you? "))       # "28" -> 28
height = float(input("Height in metres? "))  # "1.75" -> 1.75
```

If the user types something that isn't a number, `int()` raises a `ValueError`.
You'll learn to handle that gracefully on Day 22.

> 💡 The lesson file uses a flag `INTERACTIVE = False` so it can run without
> waiting for you to type. Change it to `True` to try it yourself!

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Forgetting the `f`: `"Hi {name}"` | Prints `Hi {name}` literally | `f"Hi {name}"` |
| `age = input("Age? ")` then `age + 1` | `TypeError` (`age` is a string!) | `age = int(input("Age? "))` |
| `int("3.5")` from input | `ValueError` | `float(...)`, or `int(float(...))` |
| `f"{price:.2}"` expecting `19.99` | `.2` means 2 *significant digits*: `2e+01` | Use `.2f` for decimal places |
| Same quotes inside and outside: `f"{d["key"]}"` | `SyntaxError` before Python 3.12 | Use the other quote type inside: `f"{d['key']}"` |
| Wanting literal braces | `f"{x}"` substitutes `x` | Double them: `f"{{x}}"` prints `{x}` |
| `round(2.675, 2)` expecting `2.68` | Gives `2.67` (float precision) | Format with `:.2f` for display, or use `Decimal` for money |

---

## 🧠 Pro Corner

**The format spec mini-language.** The full grammar is:

```
[[fill]align][sign][z][#][0][width][grouping][.precision][type]
```

- `align`: `<` `>` `^` and `=` (pad *after* the sign: `f"{-42:=8}"` gives `-     42`)
- `sign`: `+` (always), `-` (default), space (a space for positives, so columns line up)
- `z` (3.11+): turns `-0.0` into `0.0` after rounding
- `#`: alternate form, e.g. `f"{255:#x}"` gives `0xff` and `f"{5:#b}"` gives `0b101`
- `grouping`: `,` or `_`, e.g. `f"{10**8:_}"` gives `100_000_000`
- `type`: `d f e g % s x X o b c n`

**Specs can be nested and computed:** `f"{value:{width}.{precision}f}"` or
`f"{text:{fill}^{width}}"`. That's handy for table widths computed at runtime.

**Conversions** run before formatting: `!r` calls `repr()` (which shows quotes and
escapes, ideal for logs and debugging), `!s` calls `str()`, and `!a` calls
`ascii()`. `f"{name!r}"` gives `'Maya'`.

**Objects control their own formatting** via `__format__`. That's why
`f"{datetime.now():%Y-%m-%d}"` works: `datetime` interprets the spec as
`strftime` codes. The built-in `format(value, spec)` calls the same machinery.

**Security: never use `str.format()` on a template the user controls.**
`"{0.__class__.__init__.__globals__}".format(obj)` can leak internals. For
user-supplied templates use `string.Template("Hello $name").safe_substitute(...)`.
Similarly, never build SQL or shell commands with f-strings. Use parameterised
queries (Day 47) and argument lists (Day 48).

**Performance:** f-strings compile to dedicated bytecode (`FORMAT_VALUE` and
`BUILD_STRING`, or `FORMAT_SIMPLE` / `FORMAT_WITH_SPEC` in 3.13+) and beat both `.format()` and `%`.
They're evaluated **eagerly**, though. For logging, use
`logger.debug("x=%s", x)` so the string is only built if the message is
actually emitted (Day 42).

**Python 3.12 (PEP 701)** formalised f-strings in the grammar. Quotes can be
reused inside (`f"{d["key"]}"`), expressions can span lines, and comments are
allowed. Avoid these in code that must run on 3.10/3.11.

**`input()` details:** it strips the trailing newline, writes the prompt to stdout,
and raises `EOFError` when input is closed (e.g. piped input runs out, or Ctrl+D /
Ctrl+Z+Enter). Command-line tools usually prefer arguments (`argparse`, Day 48)
over prompts, because they can be scripted.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), write your code under each exercise, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Introduce yourself with an f-string | 🟢 |
| 2 | Rounding with `.2f` | 🟢 |
| 3 | Expressions inside `{ }` | 🟢 |
| 4 | Converting "user input" | 🟢 |
| 5 | A table row with alignment | 🟡 |
| 6 | Big numbers and percentages | 🟡 |
| 7 | A digital clock with zero padding | 🟡 |
| 8 | Dynamic width and `=` debugging | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What are the three ways to format strings in Python, and which is preferred?</b></summary>

`%` formatting (`"%s" % x`), `str.format()` (`"{}".format(x)`) and f-strings
(`f"{x}"`, Python 3.6+). f-strings are preferred: they're the most readable and the
fastest. `string.Template` is a fourth option, used for untrusted templates.
</details>

<details>
<summary><b>Q2. What type does <code>input()</code> return?</b></summary>

Always `str`, even if the user types digits. Convert it explicitly with
`int()` / `float()` and handle the `ValueError` for invalid input.
</details>

<details>
<summary><b>Q3. What is the difference between <code>str()</code> and <code>repr()</code>, and how do you choose in an f-string?</b></summary>

`str()` is the readable, user-facing form, and `repr()` is the unambiguous,
developer-facing form (often valid Python). For `"hi"`: `str` gives `hi` and
`repr` gives `'hi'`. In f-strings, `{x}` uses `str` (via `format`), while `{x!r}`
uses `repr`. `{x=}` uses `repr` by default.
</details>

<details>
<summary><b>Q4. How would you print 1234567.891 as <code>$1,234,567.89</code>?</b></summary>

`f"${value:,.2f}"`. The `,` adds thousands separators and `.2f` rounds to 2
decimal places. For locale-aware currency, look at the `locale` module or the
third-party `babel` library.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I ran `lesson.py` again with `INTERACTIVE = True` and typed my own answers
- [ ] I can format numbers with decimal places, separators and percentages
- [ ] I can align text in columns
- [ ] I always convert `input()` before doing maths
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I can read the format spec grammar and nest specs

---

## 📚 Further reading

- [Fancier output formatting (tutorial)](https://docs.python.org/3/tutorial/inputoutput.html#fancier-output-formatting)
- [Format specification mini-language](https://docs.python.org/3/library/string.html#format-specification-mini-language)
- [Built-in `input()`](https://docs.python.org/3/library/functions.html#input)
- [Template strings](https://docs.python.org/3/library/string.html#template-strings)
- [PEP 498 - Literal string interpolation](https://peps.python.org/pep-0498/) · [PEP 701](https://peps.python.org/pep-0701/)

---

[⬅️ Day 04](../Day-04-Strings/README.md) · [🏠 Course Home](../README.md) · [Day 06 ➡️](../Day-06-Conditionals/README.md)
