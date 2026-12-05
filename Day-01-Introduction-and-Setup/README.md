# Day 01 - Introduction & Setup

> **Phase 1 - Foundations** · ⏱️ ~45 min · Level: 🟢 Beginner

[🏠 Course Home](../README.md) · [Day 02 - Variables & Data Types ➡️](../Day-02-Variables-and-Data-Types/README.md)

---

## 🎯 What you'll learn today

- What Python is and why it's one of the most popular languages in the world
- How to install Python and check that it works
- Two ways to run Python: the interactive **REPL** and **script files**
- How to display output with `print()` (including `sep` and `end`)
- How to write **comments** that explain your code
- How to read an **error message** without panicking

---

## 📖 Lesson

### 1. What is Python?

Python is a **programming language**: a way to give instructions to a computer
that both humans and machines can read. It was created by Guido van Rossum and
first released in 1991. It's famous for being **readable**. Python code often
looks almost like English:

```python
if temperature > 30:
    print("It's hot today!")
```

Python is used for web apps (Instagram, YouTube's backend), data science and AI,
automation scripts, games, scientific research, and teaching beginners.

**Key facts:**

| Feature | What it means for you |
|---------|----------------------|
| **Interpreted** | You run code right away. No separate "compile" step. |
| **High-level** | Python manages memory for you. You focus on the problem. |
| **Dynamically typed** | You don't declare types like "this is a number". Python works it out. |
| **Batteries included** | A huge standard library ships with Python. |
| **Indentation matters** | Spaces at the start of a line are part of the syntax (more on Day 6). |

### 2. Installing Python

1. Go to [python.org/downloads](https://www.python.org/downloads/) and download the latest Python 3.
2. **Windows:** run the installer and **tick "Add python.exe to PATH"** before clicking *Install Now*.
3. **macOS:** run the `.pkg` installer, or use Homebrew: `brew install python`.
4. **Linux:** Python is usually pre-installed. Otherwise: `sudo apt install python3`.

Check it works by opening a terminal and typing:

```bash
python --version      # Windows
python3 --version     # macOS / Linux
```

```
Python 3.12.4
```

Any version **3.10 or newer** works for this course.

> 💡 On macOS/Linux, use `python3` wherever this course writes `python`.

### 3. The REPL: Python's playground

Type `python` (or `python3`) on its own and press Enter. You'll see `>>>`.
This is the **REPL** (**R**ead, **E**valuate, **P**rint, **L**oop). Type code, press
Enter, and see the result instantly:

```python
>>> 2 + 3
5
>>> print("Hello!")
Hello!
>>> exit()
```

Use the REPL to try small ideas quickly. Use **script files** for real programs.

### 4. Your first script

A script is a text file ending in `.py`. Create `hello.py` containing:

```python
print("Hello, World!")
```

Run it from a terminal in the same folder:

```bash
python hello.py
```

```
Hello, World!
```

Congratulations, you're a programmer! 🎉

### 5. `print()` in depth

`print()` is a **function**: a named, reusable piece of code. You call it with
parentheses and give it values (called *arguments*) to display.

```python
print("Python")              # a piece of text (a "string") in quotes
print(42)                    # a number - no quotes needed
print("I am", 25, "years")   # several values, separated by commas
print()                      # an empty line
```

```
Python
42
I am 25 years

```

Two handy options:

- `sep` is what goes **between** values (default: a space)
- `end` is what goes **after** the last value (default: a new line `"\n"`)

```python
print("2026", "12", "02", sep="-")   # 2026-12-02
print("Loading", end="...")
print("done!")                        # Loading...done!
```

Strings can use **single** or **double** quotes. Pick one style and be consistent:

```python
print('single quotes')
print("double quotes")
print("It's easy to put an apostrophe inside double quotes")
```

### 6. Comments

A **comment** starts with `#`. Python ignores everything after the `#` on that line.
Comments are notes for humans, including future you.

```python
# This whole line is a comment
print("Hi")  # a comment can also follow code

# print("This line is 'commented out', so it won't run")
```

Good comments explain **why**, not just *what*:

```python
# Bad:  add 1 to count
# Good: the list is 0-indexed, so add 1 to show a human-friendly position
```

A text in triple quotes at the top of a file is a **docstring**. It describes what
the file (or later, a function) does:

```python
"""
greeting.py - prints a friendly welcome message.
"""
```

### 7. Reading error messages

Errors are normal. Every programmer sees them all day. Python tells you
**where** the problem is and **what** it is:

```python
print("Hello"
```

```
  File "hello.py", line 1
    print("Hello"
         ^
SyntaxError: '(' was never closed
```

Read errors **from the bottom up**:

1. **Last line** = the type of error and a description (`SyntaxError: '(' was never closed`)
2. **Above it** = the file and line number where Python noticed the problem

| Error | Usually means |
|-------|---------------|
| `SyntaxError` | The code isn't valid Python (missing bracket, quote or colon) |
| `NameError` | You used a name Python doesn't know (often a typo, like `Print`) |
| `IndentationError` | Spaces at the start of a line are wrong |
| `TypeError` | You combined values that don't fit together (e.g. `"age: " + 5`) |

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `Print("hi")` | `NameError: name 'Print' is not defined` | Python is **case-sensitive**. Use `print`. |
| `print("hi)` | `SyntaxError: unterminated string literal` | Close every quote you open. |
| `print "hi"` | `SyntaxError: Missing parentheses...` | That's Python 2 syntax. In Python 3, `print` needs `( )`. |
| Typing `python hello.py` inside the REPL (`>>>`) | `SyntaxError` | Type `exit()` first. Run scripts from the terminal, not the REPL. |
| `'python' is not recognized...` (Windows) | Python isn't on your PATH | Re-run the installer and tick **Add python.exe to PATH**, or use `py hello.py`. |
| Smart quotes `“hi”` copied from a document | `SyntaxError: invalid character` | Use plain keyboard quotes `"hi"`. |

---

## 🧠 Pro Corner

**How CPython actually runs your file.** "Python" is a language specification;
**CPython** (from python.org) is the reference *implementation*. Running
`python hello.py`:

1. **Tokenizes and parses** the source into an Abstract Syntax Tree (AST). Try `python -m ast hello.py` on Python 3.9+.
2. **Compiles** the AST into **bytecode**: compact instructions for a virtual machine.
3. **Executes** the bytecode on the CPython VM, a big evaluation loop written in C.

You can see the bytecode yourself:

```python
import dis
dis.dis('print("Hello")')
```

Imported modules get their bytecode cached in `__pycache__/*.pyc` so the next
import skips compilation. The script you run directly is **not** cached.

**Other implementations:** PyPy (JIT-compiled, often much faster for pure-Python
loops), MicroPython (microcontrollers), and GraalPy. Python 3.13 also ships
an experimental JIT and a free-threaded (no-GIL) build.

**`print()` is more flexible than it looks:**

```python
import sys
print("warning!", file=sys.stderr)     # write to standard error, not standard output
print("progress", end="\r", flush=True)  # overwrite the same line (progress bars)
print(*["a", "b", "c"], sep=", ")        # unpack any iterable into arguments
```

`print` converts each argument with `str()`, joins them with `sep`, appends
`end`, and writes to `file` (default `sys.stdout`). Output is **buffered**: when
stdout is piped rather than a terminal it may not appear immediately. Use
`flush=True` or run `python -u` for unbuffered output.

**Useful interpreter flags:**

| Command | Does |
|---------|------|
| `python -i script.py` | Run the script, then drop into the REPL with its variables loaded |
| `python -m module` | Run a module as a script (`python -m http.server`, `python -m venv .venv`) |
| `python -c "print(1+1)"` | Run a one-liner |
| `python -X importtime -c "import json"` | Show how long each import takes |
| `python -W error script.py` | Turn warnings into errors (great in CI) |

**Shebang line:** on macOS/Linux, starting a script with `#!/usr/bin/env python3`
and running `chmod +x script.py` lets you run it as `./script.py`. On Windows,
the `py` launcher understands shebangs too.

**Python 3.13's new REPL** has colour, multi-line editing and paste mode. Older
versions can use `python -m asyncio` for an async-aware REPL, or install IPython
for a power-user REPL.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), write your code under each exercise, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Hello, Python! | 🟢 |
| 2 | Introduce yourself (several arguments) | 🟢 |
| 3 | Joining with `sep` | 🟢 |
| 4 | Staying on one line with `end` | 🟢 |
| 5 | Comment out a line | 🟡 |
| 6 | Fix the broken code | 🟡 |
| 7 | Draw a box | 🟡 |
| 8 | Spell it out with a single `print` | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. Is Python compiled or interpreted?</b></summary>

Both, in a sense. CPython **compiles** source code to bytecode, then **interprets**
that bytecode on a virtual machine. There is no separate, ahead-of-time compile
step to machine code like in C. Some implementations (PyPy) add a JIT compiler
that turns hot bytecode into machine code at runtime.
</details>

<details>
<summary><b>Q2. What is the difference between Python and CPython?</b></summary>

Python is the language (syntax plus semantics). CPython is the reference implementation
written in C. Others include PyPy, Jython (JVM), IronPython (.NET) and MicroPython.
</details>

<details>
<summary><b>Q3. What do <code>sep</code> and <code>end</code> do in <code>print()</code>?</b></summary>

`sep` is the string inserted *between* arguments (default `" "`). `end` is the
string written *after* the last argument (default `"\n"`).
</details>

<details>
<summary><b>Q4. What is the purpose of <code>__pycache__</code>?</b></summary>

It stores compiled bytecode (`.pyc`) for **imported** modules so Python can skip
recompiling them next time if the source hasn't changed. It's safe to delete and
should be listed in `.gitignore`.
</details>

---

## ✅ Checklist

- [ ] Python 3.10+ is installed and `python --version` works
- [ ] I opened the REPL, ran a calculation, and exited with `exit()`
- [ ] I ran `lesson.py` and read every comment
- [ ] I can use `print()` with several arguments, `sep` and `end`
- [ ] I can write comments and comment out a line
- [ ] I can read an error message from the bottom up
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenge and tried `dis.dis()`

---

## 📚 Further reading

- [The Python Tutorial - Using the interpreter](https://docs.python.org/3/tutorial/interpreter.html)
- [Built-in function `print()`](https://docs.python.org/3/library/functions.html#print)
- [Errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
- [The `dis` module (bytecode)](https://docs.python.org/3/library/dis.html)
- [PEP 20 - The Zen of Python](https://peps.python.org/pep-0020/)

---

[🏠 Course Home](../README.md) · [Day 02 ➡️](../Day-02-Variables-and-Data-Types/README.md)
