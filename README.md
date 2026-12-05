# 🐍 Ultimate Python Course — 50 Days of Python

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Days](https://img.shields.io/badge/Days-50-success)
![Dependencies](https://img.shields.io/badge/Dependencies-none%20(stdlib%20only)-brightgreen)
![Level](https://img.shields.io/badge/Level-Beginner%20%E2%86%92%20Pro-orange)

🐍 Welcome to the **50 Days of Python Challenge**! 🚀 This repository is your gateway to mastering Python in just 50 days. Whether you're a complete beginner starting your coding journey or an intermediate learner aiming to sharpen your programming skills, this challenge is thoughtfully crafted to help you grow every day.

Every day comes with **lesson notes**, a **runnable, line-by-line commented lesson**, **practice exercises that check themselves**, and **fully explained solutions**. Beginners get plain-English explanations of every line. Experienced developers get a **🧠 Pro Corner** every day: what happens under the hood, performance, idioms, edge cases and interview questions.

> **No installs beyond Python itself.** Every file uses only the standard library and runs offline.

---

## 📌 Table of contents

- [Who is this course for?](#-who-is-this-course-for)
- [How each day is organised](#-how-each-day-is-organised)
- [Getting started](#-getting-started)
- [Two ways to take the course](#-two-ways-to-take-the-course)
- [The 50-day roadmap](#-the-50-day-roadmap)
- [Check your work](#-check-your-work)
- [Quick reference](#-quick-reference)
- [Contributing](#-contributing)

---

## 👥 Who is this course for?

| You are... | You'll get... |
|------------|---------------|
| 🟢 **A complete beginner** | A gentle path from "what is Python?" to building real programs. Every line of code is explained, and nothing is used before it is taught. |
| 🟡 **An intermediate learner** | A structured review that fills the gaps: comprehensions, closures, generators, decorators, OOP, testing, typing and more. |
| 🔴 **An experienced developer** | Pro Corners on CPython internals, bytecode, memory, performance, concurrency and idiomatic design, plus 🔴 challenge exercises and interview questions. |

---

## 🗂️ How each day is organised

```
Day-07-While-Loops/
├── README.md      👈 Start here: the lesson, common mistakes, Pro Corner, interview Qs
├── lesson.py      👈 Run it and read it: every concept, commented line by line
├── exercises.py   👈 Your turn: 6-8 exercises (🟢 beginner · 🟡 intermediate · 🔴 pro)
└── solutions.py   👈 Worked solutions with explanations and "pro" alternatives
```

**Project days** (Days 20, 30, 38 and 50) ship a `README.md` with the brief, a `starter.py` skeleton for you to build in, and a complete `solution.py`.

Markers you'll see in the code:

| Marker | Meaning |
|--------|---------|
| `# NOTE:` | Extra explanation for beginners |
| `# PRO TIP:` | Deeper insight for experienced developers |
| `# GOTCHA:` | A common trap and how to avoid it |

---

## 🚀 Getting started

**1. Install Python 3.10 or newer** from [python.org/downloads](https://www.python.org/downloads/).
On Windows, tick **"Add python.exe to PATH"** in the installer.

**2. Check that it works.** Open a terminal (Command Prompt, PowerShell or Terminal):

```bash
python --version        # Windows
python3 --version       # macOS / Linux
```

**3. Get the course:**

```bash
git clone https://github.com/AnshumaanSinghh/Ultimate-Python-Course.git
cd Ultimate-Python-Course
```

(No Git? Click the green **Code** button on GitHub, then **Download ZIP**.)

**4. Run your first lesson:**

```bash
cd Day-01-Introduction-and-Setup
python lesson.py
```

**5. Pick an editor.** [VS Code](https://code.visualstudio.com/) with the Python extension is a great free choice. [PyCharm Community](https://www.jetbrains.com/pycharm/) works well too.

---

## 🧭 Two ways to take the course

**🟢 The beginner path (about 1 to 1.5 hours a day)**

1. Read the day's `README.md`.
2. Run `lesson.py`, then read it top to bottom. Change things and run it again.
3. Open `exercises.py`, solve the 🟢 and 🟡 exercises, and run `python exercises.py` to check yourself.
4. Only then compare with `solutions.py`.
5. Tick the ✅ checklist at the bottom of the day's README.

**🔴 The pro path (about 30 to 45 minutes a day)**

1. Skim the lesson and jump to the **🧠 Pro Corner**.
2. Solve the 🔴 challenges first and look for the `# PRO VERSION:` notes in the solutions.
3. Answer the 💼 interview questions without peeking.
4. Pros can start at Day 13 and still get value from every day after it.

> 💡 **Tip:** Don't binge. Doing one day *every* day beats seven days in one weekend. Typing code yourself, instead of copy-pasting, is how it sticks.

---

## 🗺️ The 50-day roadmap

### Phase 1 — Foundations (Days 1-10)

| Day | Topic | What you'll cover |
|:---:|-------|-------------------|
| 01 | [Introduction & Setup](Day-01-Introduction-and-Setup/README.md) | What Python is, installing it, the REPL, running scripts, `print()`, comments, reading error messages |
| 02 | [Variables & Data Types](Day-02-Variables-and-Data-Types/README.md) | Variables as names, `int`, `float`, `str`, `bool`, `None`, `type()`, naming rules, dynamic typing, type conversion |
| 03 | [Operators](Day-03-Operators/README.md) | Arithmetic (`//`, `%`, `**`), comparison, logical, assignment, identity and membership operators, precedence |
| 04 | [Strings](Day-04-Strings/README.md) | Indexing, slicing, immutability, common string methods, escape characters, multi-line and raw strings |
| 05 | [String Formatting & Input](Day-05-String-Formatting-and-Input/README.md) | f-strings, format specifiers, `input()`, converting user input, building simple interactive programs |
| 06 | [Conditionals](Day-06-Conditionals/README.md) | `if` / `elif` / `else`, truthiness, nested conditions, conditional expressions, `match` statements |
| 07 | [While Loops](Day-07-While-Loops/README.md) | `while`, counters and accumulators, `break`, `continue`, loop `else`, avoiding infinite loops |
| 08 | [For Loops & Range](Day-08-For-Loops-and-Range/README.md) | `for`, `range()`, iterating strings, `enumerate()`, `zip()`, nested loops, loop patterns |
| 09 | [Lists](Day-09-Lists/README.md) | Creating, indexing and slicing lists, list methods, mutability, sorting, copying (shallow vs deep) |
| 10 | [Tuples & Unpacking](Day-10-Tuples-and-Unpacking/README.md) | Tuples, immutability, packing and unpacking, star expressions, swapping, when to use tuples vs lists |

### Phase 2 — Data Structures & Functions (Days 11-20)

| Day | Topic | What you'll cover |
|:---:|-------|-------------------|
| 11 | [Dictionaries](Day-11-Dictionaries/README.md) | Key-value pairs, `get()`, looping over items, dict methods, nested dicts, hashing basics |
| 12 | [Sets](Day-12-Sets/README.md) | Unique values, set operations (union, intersection, difference), `frozenset`, fast membership tests |
| 13 | [Comprehensions](Day-13-Comprehensions/README.md) | List, dict and set comprehensions, filtering, nested comprehensions, readability limits |
| 14 | [Functions Basics](Day-14-Functions-Basics/README.md) | `def`, parameters vs arguments, `return`, docstrings, functions as building blocks |
| 15 | [Function Arguments](Day-15-Function-Arguments/README.md) | Default and keyword arguments, `*args`, `**kwargs`, keyword-only and positional-only parameters, the mutable-default trap |
| 16 | [Scope & Closures](Day-16-Scope-and-Closures/README.md) | The LEGB rule, `global`, `nonlocal`, closures, functions as first-class objects |
| 17 | [Lambda & Functional Tools](Day-17-Lambda-and-Functional-Tools/README.md) | `lambda`, `map()`, `filter()`, `sorted(key=...)`, `functools.reduce` and `partial`, `any()` / `all()` |
| 18 | [Recursion](Day-18-Recursion/README.md) | Base and recursive cases, the call stack, recursion limits, memoization with `lru_cache` |
| 19 | [Modules & Packages](Day-19-Modules-and-Packages/README.md) | `import` styles, `if __name__ == "__main__"`, writing your own modules and packages, a standard library tour |
| 20 | [🛠️ Project: Contact Book](Day-20-Project-Contact-Book/README.md) | Build a menu-driven contact manager with lists, dicts, functions and input validation |

### Phase 3 — Files, Errors & the Standard Library (Days 21-30)

| Day | Topic | What you'll cover |
|:---:|-------|-------------------|
| 21 | [File Handling](Day-21-File-Handling/README.md) | `open()`, read/write modes, `with`, encodings, `pathlib`, working with folders |
| 22 | [Exceptions](Day-22-Exceptions/README.md) | `try` / `except` / `else` / `finally`, raising errors, custom exceptions, exception chaining, EAFP vs LBYL |
| 23 | [CSV & JSON](Day-23-CSV-and-JSON/README.md) | The `csv` and `json` modules, `DictReader` / `DictWriter`, serialising Python objects |
| 24 | [Dates & Times](Day-24-Dates-and-Times/README.md) | `datetime`, `date`, `timedelta`, formatting and parsing, time zones with `zoneinfo`, the `time` module |
| 25 | [Regular Expressions](Day-25-Regular-Expressions/README.md) | The `re` module, patterns, groups, `findall` / `sub`, flags, validating and extracting text |
| 26 | [Collections & Itertools](Day-26-Collections-and-Itertools/README.md) | `Counter`, `defaultdict`, `deque`, `namedtuple`, `OrderedDict`, plus `itertools` and `math` / `random` |
| 27 | [Iterators & Generators](Day-27-Iterators-and-Generators/README.md) | The iterator protocol, `yield`, generator expressions, lazy evaluation, `yield from` |
| 28 | [Decorators](Day-28-Decorators/README.md) | Functions that wrap functions, `functools.wraps`, decorators with arguments, practical decorators |
| 29 | [Context Managers](Day-29-Context-Managers/README.md) | `with`, `__enter__` / `__exit__`, `contextlib.contextmanager`, suppressing and handling errors |
| 30 | [🛠️ Project: Expense Tracker](Day-30-Project-Expense-Tracker/README.md) | Build an expense tracker that saves to JSON, handles bad input and prints monthly reports |

### Phase 4 — Object-Oriented Python (Days 31-38)

| Day | Topic | What you'll cover |
|:---:|-------|-------------------|
| 31 | [Classes & Objects](Day-31-Classes-and-Objects/README.md) | `class`, `__init__`, attributes, methods, `self`, objects as bundles of data and behaviour |
| 32 | [Class & Static Methods](Day-32-Class-and-Static-Methods/README.md) | Class vs instance attributes, `@classmethod` (alternative constructors), `@staticmethod` |
| 33 | [Inheritance](Day-33-Inheritance/README.md) | Subclasses, overriding, `super()`, multiple inheritance, the MRO, composition vs inheritance |
| 34 | [Polymorphism & ABCs](Day-34-Polymorphism-and-ABCs/README.md) | Duck typing, polymorphism, abstract base classes with `abc`, interfaces in Python |
| 35 | [Magic Methods](Day-35-Magic-Methods/README.md) | `__str__` / `__repr__`, comparisons, arithmetic operators, `__len__`, `__getitem__`, `__iter__`, `__call__` |
| 36 | [Encapsulation & Properties](Day-36-Encapsulation-and-Properties/README.md) | `_protected` and `__private` names, `@property`, setters and validation, `__slots__` |
| 37 | [Dataclasses & Enums](Day-37-Dataclasses-and-Enums/README.md) | `@dataclass`, `field()`, frozen and ordered dataclasses, `Enum`, `auto()`, `IntEnum` |
| 38 | [🛠️ Project: Library Management](Day-38-Project-Library-Management/README.md) | Design an object-oriented library system with books, members, loans and fines |

### Phase 5 — Professional Python (Days 39-46)

| Day | Topic | What you'll cover |
|:---:|-------|-------------------|
| 39 | [Type Hints](Day-39-Type-Hints/README.md) | Annotations, `Optional` / unions, generics, `TypedDict`, `Protocol`, `Callable`, static checking with mypy |
| 40 | [Virtual Environments & Packaging](Day-40-Virtual-Environments-and-Packaging/README.md) | `venv`, `pip`, `requirements.txt`, `pyproject.toml`, semantic versioning, inspecting installed packages |
| 41 | [Testing](Day-41-Testing/README.md) | `unittest`, assertions, fixtures (`setUp`), mocking, `doctest`, an intro to pytest, test-driven development |
| 42 | [Debugging & Logging](Day-42-Debugging-and-Logging/README.md) | Reading tracebacks, `breakpoint()` / `pdb`, the `logging` module, log levels, handlers and formatters |
| 43 | [Clean Code & PEP 8](Day-43-Clean-Code-and-PEP8/README.md) | PEP 8, naming, docstrings (PEP 257), the Zen of Python, refactoring, linters and formatters (ruff, black) |
| 44 | [Concurrency: Threads & Processes](Day-44-Concurrency-Threads-and-Processes/README.md) | `threading`, locks, `multiprocessing`, `concurrent.futures`, the GIL, I/O-bound vs CPU-bound work |
| 45 | [Async Python](Day-45-Async-Python/README.md) | `async` / `await`, the event loop, `asyncio.gather`, tasks, timeouts, async vs threads |
| 46 | [HTTP & APIs](Day-46-HTTP-and-APIs/README.md) | HTTP basics, `urllib.request`, JSON APIs, error handling, a tiny local server with `http.server` |

### Phase 6 — Applied Python & Capstone (Days 47-50)

| Day | Topic | What you'll cover |
|:---:|-------|-------------------|
| 47 | [Databases with SQLite](Day-47-Databases-with-SQLite/README.md) | `sqlite3`, SQL basics (CRUD), parameterised queries, transactions, avoiding SQL injection |
| 48 | [Automation & CLI Tools](Day-48-Automation-and-CLI-Tools/README.md) | `argparse`, `os` / `shutil` / `pathlib`, `subprocess`, building a file organiser |
| 49 | [Performance & Profiling](Day-49-Performance-and-Profiling/README.md) | Big-O in practice, `timeit`, `cProfile`, choosing data structures, caching, Pythonic speed-ups |
| 50 | [🏆 Capstone: Task Manager](Day-50-Capstone-Task-Manager/README.md) | A complete CLI task manager: package layout, OOP, SQLite storage, `argparse`, logging and a test suite |

---

## ✅ Check your work

Every `exercises.py` file has a built-in self-check:

```bash
cd Day-07-While-Loops
python exercises.py
```

```
Day 07 - Self-check
----------------------------------------
  [PASS] Exercise 1 - Countdown
  [FAIL] Exercise 2 - Sum to N -> total should be 5050 for n = 100, got 4950
...
5/7 checks passed
```

To check the **whole course** (handy for contributors and pros) run the verifier from the repo root. It runs every lesson, exercise, solution, project demo and test suite:

```bash
python scripts/verify_course.py          # all 50 days
python scripts/verify_course.py 10-15    # just some days
```

---

## 📎 Quick reference

- [📄 Python cheat sheet](CHEATSHEET.md): syntax, built-ins and idioms on one page
- [📚 Official Python tutorial](https://docs.python.org/3/tutorial/)
- [📚 Python standard library docs](https://docs.python.org/3/library/)

---

## 📈 Track your progress

Copy this into your own notes (or fork the repo and tick it here) as you go:

```
Phase 1  [ ] 01 [ ] 02 [ ] 03 [ ] 04 [ ] 05 [ ] 06 [ ] 07 [ ] 08 [ ] 09 [ ] 10
Phase 2  [ ] 11 [ ] 12 [ ] 13 [ ] 14 [ ] 15 [ ] 16 [ ] 17 [ ] 18 [ ] 19 [ ] 20
Phase 3  [ ] 21 [ ] 22 [ ] 23 [ ] 24 [ ] 25 [ ] 26 [ ] 27 [ ] 28 [ ] 29 [ ] 30
Phase 4  [ ] 31 [ ] 32 [ ] 33 [ ] 34 [ ] 35 [ ] 36 [ ] 37 [ ] 38
Phase 5  [ ] 39 [ ] 40 [ ] 41 [ ] 42 [ ] 43 [ ] 44 [ ] 45 [ ] 46
Phase 6  [ ] 47 [ ] 48 [ ] 49 [ ] 50
```

---

## 🤝 Contributing

Found a typo, a confusing explanation or a better exercise? Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) first. It describes the structure every day follows and how to run the verifier before you open a pull request.

If this course helps you, please ⭐ **star the repo** so more learners can find it.

**Happy coding, and see you on Day 1!** 🐍
