# Day 19 - Modules & Packages

> **Phase 2 - Data Structures & Functions** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 18 - Recursion](../Day-18-Recursion/README.md) · [🏠 Course Home](../README.md) · [Day 20 - Project: Contact Book ➡️](../Day-20-Project-Contact-Book/README.md)

---

## 🎯 What you'll learn today

- What **modules** and **packages** are, and why splitting code into files matters
- The different `import` styles and when to use each one
- How to write and import **your own module**
- Why every script should use `if __name__ == "__main__":`
- How to build a **package** with `__init__.py`, `__all__` and relative imports
- Where Python looks for modules (`sys.path`) and how it caches them (`sys.modules`)
- A tour of useful **standard library** modules

This folder contains extra files the lesson uses:

```
Day-19-Modules-and-Packages/
├── lesson.py, exercises.py, solutions.py
├── greetings.py        <- a simple module
└── toolkit/            <- a package
    ├── __init__.py     <- the package's front door
    ├── __main__.py     <- runs with: python -m toolkit
    ├── geometry.py
    ├── text.py
    └── report.py       <- uses relative imports
```

---

## 📖 Lesson

### 1. What is a module?

A **module** is any `.py` file. Python's **standard library** is hundreds of modules
that come pre-installed: `math`, `random`, `json`, `datetime`... Loading one is an
`import`:

```python
import math

print(math.sqrt(81))   # 9.0
print(math.pi)         # 3.141592653589793
```

The module becomes a **namespace**: everything inside is reached with a dot, so
`math.floor` never clashes with a `floor` variable of your own.

### 2. Import styles

```python
import random                     # 1. whole module: random.randint(1, 6)
from math import floor, ceil      # 2. specific names: floor(3.7)
import statistics as stats        # 3. alias: stats.mean([1, 2, 3])
from math import sqrt as root     # 4. renamed name: root(16)
from math import *                # 5. everything - AVOID (where did that name come from?)
```

PEP 8 says: imports go at the **top** of the file, one per line, grouped as
**standard library**, then **third-party**, then **your own modules**.

### 3. Your own module

Any `.py` file in the same folder can be imported by its file name (without `.py`).
With `greetings.py` next to your script:

```python
# greetings.py
DEFAULT_GREETING = "Hello"

def greet(name, greeting=DEFAULT_GREETING):
    return f"{greeting}, {name}!"
```

```python
# lesson.py
import greetings
print(greetings.greet("Ana"))     # Hello, Ana!
```

Names that start with `_` are **private by convention**: they're internal helpers
that other code shouldn't rely on. `from greetings import *` skips them.

### 4. `if __name__ == "__main__":`

Python sets a special variable `__name__` in every module:

| How the file is used | Value of `__name__` |
|----------------------|--------------------|
| Run directly: `python greetings.py` | `"__main__"` |
| Imported: `import greetings` | `"greetings"` |

So code under this check runs **only** when you run the file yourself, not when
someone imports it:

```python
def main():
    print(greet("World"))

if __name__ == "__main__":
    main()
```

This keeps imports free of surprises (like printing or asking for input) and lets one
file be both a reusable module *and* a runnable script.

### 5. Packages

A **package** is a folder of modules containing an `__init__.py` file. It lets you
organise bigger projects:

```python
import toolkit                       # runs toolkit/__init__.py
from toolkit import geometry         # a submodule
from toolkit.text import slugify     # one function from a submodule

print(slugify("Hello, World!"))      # hello-world
print(geometry.circle_area(3))       # 28.274...
```

`__init__.py` can **re-export** handy names so users can write `from toolkit import slugify`,
and define `__all__`, the list of public names:

```python
# toolkit/__init__.py
from .geometry import circle_area, rectangle_area
from .text import slugify, word_count

__all__ = ["circle_area", "rectangle_area", "slugify", "word_count"]
```

The leading dot is a **relative import** ("from *this* package"). `from . import text`
imports a sibling module. Relative imports only work inside packages.

### 6. Where Python looks for modules

`import x` searches the folders in **`sys.path`**, in order:

1. The folder of the script you ran
2. Folders in the `PYTHONPATH` environment variable (if set)
3. The standard library
4. `site-packages` (where `pip install` puts third-party packages)

Once imported, a module is cached in **`sys.modules`**. Importing it again anywhere
in the program returns the *same* object without re-running its code.

> ⚠️ Never name your own file `random.py`, `math.py`, `json.py` and so on. Your script's
> folder is searched first, so it would **shadow** the real module.

### 7. Standard library highlights

| Module | Use it for |
|--------|------------|
| `math`, `statistics`, `random` | Maths, averages and medians, random numbers |
| `datetime`, `time` | Dates, times, durations (Day 24) |
| `pathlib`, `os`, `shutil` | Files and folders (Days 21 and 48) |
| `json`, `csv` | Reading and writing data files (Day 23) |
| `re` | Pattern matching in text (Day 25) |
| `collections`, `itertools` | Power-up data structures and loops (Day 26) |
| `sys`, `platform` | Information about Python and the computer |
| `textwrap`, `string` | Formatting and text helpers |

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Naming your file `random.py` and then `import random` | `AttributeError: module 'random' has no attribute 'randint'` | Rename your file (and delete its `__pycache__`). |
| `import greetings.py` | `ModuleNotFoundError: No module named 'greetings.py'` | Leave off the extension: `import greetings`. |
| Running a module that uses relative imports directly (`python toolkit/report.py`) | `ImportError: attempted relative import with no known parent package` | Run it as part of the package: `python -m toolkit.report`, or import it. |
| Top-level code (prints, `input()`) in a module | It runs every time the module is imported | Put it in `main()` under `if __name__ == "__main__":`. |
| Editing a module in the REPL and re-importing it | Nothing changes: the cached copy in `sys.modules` is reused | `importlib.reload(module)` or restart the REPL. |
| `from module import *` | Names collide silently and readers can't tell where things come from | Import the names you need, or the module itself. |

---

## 🧠 Pro Corner

**How `import` works.** `import x` (1) checks `sys.modules`. If it's missing, (2) asks each
**finder** in `sys.meta_path` for a **module spec**, (3) the spec's **loader** creates a
module object, inserts it into `sys.modules` **before** executing it, then executes
the code, and (4) binds the name in your namespace. You can watch steps 2 and 3 with
`importlib.util.find_spec("json")`. Finders cover built-in modules, frozen modules
(3.11 freezes start-up modules like `os` for speed) and path-based files, and you can
add your own finder to import from zip files, databases or URLs.

**Circular imports.** Because a module enters `sys.modules` before its body finishes,
`a` importing `b` importing `a` gives `b` a *partially initialised* `a`. `import a`
then works, but `from a import thing` fails if `thing` isn't defined yet. Fixes: move
shared code to a third module, import inside the function that needs it, or
restructure. Circular imports are usually a design smell.

**Module-level `__getattr__` and `__dir__` (PEP 562)** enable lazy loading and
deprecation warnings for module attributes. `toolkit/__init__.py` uses it to import
`toolkit.report` only on first access. Large libraries (SciPy, for example) use this to keep
`import` fast. Measure import cost with `python -X importtime -c "import json"`.

**Namespace packages (PEP 420).** A folder *without* `__init__.py` can still be imported
as a "namespace package" that may span several directories. It's handy for plugin
ecosystems but confusing for normal projects, and `unittest discover` no longer
supports it (3.11+). Always add `__init__.py` to your own packages.

**`python -m`** runs a module by its import name with `sys.path[0]` set to the current
directory, so relative imports work. It powers `python -m pip`, `python -m venv`,
`python -m http.server` and your own `__main__.py`.

**Bytecode caching.** Imported modules are compiled to `__pycache__/name.cpython-XY.pyc`,
validated by source mtime (or by hash, see PEP 552). `python -B` or
`PYTHONDONTWRITEBYTECODE=1` disables writing them. The main script is never cached.

**`src` layout.** Real projects often put packages under `src/` so tests run against
the *installed* package, not whatever happens to be in the current directory. You'll
see this on Day 40 with `pyproject.toml`.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Circle area with `math` | 🟢 |
| 2 | Score summary with `statistics` | 🟢 |
| 3 | File extension with `os.path` | 🟢 |
| 4 | Ring area using the local `toolkit` package | 🟢 |
| 5 | Load a function by name with `importlib` | 🟡 |
| 6 | Which modules are available? | 🟡 |
| 7 | A module's public API | 🔴 |
| 8 | What kind of module is it? | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What's the difference between a module and a package?</b></summary>

A module is a single `.py` file. A package is a directory of modules, normally containing
an `__init__.py`, which can itself contain subpackages. Both are module *objects* at
runtime: a package is a module with a `__path__` attribute.
</details>

<details>
<summary><b>Q2. What does <code>if __name__ == "__main__":</code> do?</b></summary>

`__name__` is `"__main__"` only for the file Python was asked to run. Code under the
check runs when the file is executed as a script but not when it's imported, so a
file can be both a reusable module and a runnable program.
</details>

<details>
<summary><b>Q3. What happens when you import the same module twice?</b></summary>

The second import finds it in `sys.modules` and simply binds the cached module object.
The module's code runs only once per process (unless you call `importlib.reload`).
</details>

<details>
<summary><b>Q4. What is <code>__all__</code> used for?</b></summary>

It's a list of public names that defines what `from module import *` imports. It also
documents the module's intended public API for readers, IDEs and documentation tools.
It doesn't prevent access to other names.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py`, `python greetings.py` and `python -m toolkit`
- [ ] I can use all four import styles and know why `import *` is discouraged
- [ ] I can write my own module and import it
- [ ] I use `if __name__ == "__main__":` in my scripts
- [ ] I understand what `__init__.py`, `__all__` and relative imports do
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges and explored `importlib.util.find_spec`

---

## 📚 Further reading

- [Python tutorial - Modules](https://docs.python.org/3/tutorial/modules.html)
- [The import system](https://docs.python.org/3/reference/import.html)
- [`importlib`](https://docs.python.org/3/library/importlib.html)
- [`__main__` - top-level code environment](https://docs.python.org/3/library/__main__.html)
- [The Python Standard Library](https://docs.python.org/3/library/index.html)
- [PEP 562 - Module `__getattr__` and `__dir__`](https://peps.python.org/pep-0562/)

---

[⬅️ Day 18](../Day-18-Recursion/README.md) · [🏠 Course Home](../README.md) · [Day 20 ➡️](../Day-20-Project-Contact-Book/README.md)
