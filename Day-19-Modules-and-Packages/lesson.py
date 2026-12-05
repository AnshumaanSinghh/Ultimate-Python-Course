"""
Day 19 - Modules & Packages
===========================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Change values, re-run, break things on purpose. That's how you learn!

This folder contains extra files that this lesson imports:
    greetings.py      <- a simple MODULE
    toolkit/          <- a PACKAGE (a folder of modules with __init__.py)

Also try these commands from this folder:
    python greetings.py      <- run a module directly
    python -m toolkit        <- run a package

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid
"""

# =============================================================================
# 1. WHAT IS A MODULE?
# =============================================================================
print("=" * 60)
print("1. What is a module?")
print("=" * 60)

# A module is just a .py file full of reusable code. Python ships with
# hundreds of them - the "standard library". `import` loads one.
import math

print("math.sqrt(81) =", math.sqrt(81))   # 9.0
print("math.pi       =", math.pi)
# NOTE: the module's name becomes a variable. Everything inside it is reached
#       with a dot: math.sqrt, math.pi. This "namespace" keeps names tidy -
#       math.floor can't clash with a floor variable of your own.
print("type(math) ->", type(math).__name__)   # module - modules are objects too


# =============================================================================
# 2. IMPORT STYLES
# =============================================================================
print()
print("=" * 60)
print("2. Import styles")
print("=" * 60)

# Style 1: import the module, use module.name  (clearest - you see the source)
import random

# Style 2: import specific names directly
from math import ceil, floor

print("floor(3.7) =", floor(3.7), "| ceil(3.2) =", ceil(3.2))   # 3 | 4

# Style 3: import with a shorter alias (common for long names)
import statistics as stats

print("mean of [2, 4, 9] =", stats.mean([2, 4, 9]))           # 5

# Style 4: import a name under a different name (avoids clashes)
from math import sqrt as square_root

print("square_root(16) =", square_root(16))                    # 4.0

# GOTCHA: `from module import *` dumps every public name into your file.
#         You can't tell where names came from, and they can silently
#         overwrite your own variables. Avoid it outside the REPL.

# NOTE: Imports normally go at the TOP of a file (PEP 8), grouped as:
#       1) standard library  2) third-party packages  3) your own modules.
#       They're spread out here only so each one sits next to its explanation.

random.seed(19)                     # a fixed seed gives repeatable "random" results
print("random die roll:", random.randint(1, 6))


# =============================================================================
# 3. YOUR OWN MODULE
# =============================================================================
print()
print("=" * 60)
print("3. Your own module: greetings.py")
print("=" * 60)

# greetings.py sits in the same folder as this file, so Python can find it.
import greetings

print(greetings.greet("Ana"))                    # Hello, Ana!
print(greetings.greet("Ravi", "Namaste"))        # Namaste, Ravi!
print(greetings.farewell("Ana"))
print("DEFAULT_GREETING =", greetings.DEFAULT_GREETING)

# Every module knows its own name and the file it came from.
# (Path, from the pathlib module, makes it easy to take just the file name
#  out of a long path - more on pathlib on Day 21.)
from pathlib import Path

print("greetings.__name__ =", greetings.__name__)          # greetings
print("loaded from file   :", Path(greetings.__file__).name)   # greetings.py

# dir() lists the names a module defines. Names starting with _ are private
# by convention (Python doesn't stop you from using them, but you shouldn't).
public = [name for name in dir(greetings) if not name.startswith("_")]
print("public names:", public)


# =============================================================================
# 4. if __name__ == "__main__":
# =============================================================================
print()
print("=" * 60)
print('4. if __name__ == "__main__"')
print("=" * 60)

# When a file is RUN, Python sets its __name__ to "__main__".
# When a file is IMPORTED, __name__ is the module's name.
print("In lesson.py,  __name__ =", repr(__name__))             # '__main__'
print("In greetings,  __name__ =", repr(greetings.__name__))   # 'greetings'

# That's why greetings.py's demo code didn't print anything when we imported
# it: it lives under   if __name__ == "__main__":   so it only runs when you
# type   python greetings.py   yourself. Use this pattern in every script
# that might also be imported - it keeps imports free of side effects.


# =============================================================================
# 5. PACKAGES
# =============================================================================
print()
print("=" * 60)
print("5. Packages: the toolkit/ folder")
print("=" * 60)

import toolkit                                   # runs toolkit/__init__.py
from toolkit import geometry                     # a submodule
from toolkit.text import slugify                 # a function from a submodule

print("toolkit version:", toolkit.__version__)
print("slugify:", slugify("  Hello, World! Python 101 "))     # hello-world-python-101
print("circle area r=3:", round(geometry.circle_area(3), 2))  # 28.27
print("distance:", geometry.distance((0, 0), (3, 4)))         # 5.0

# Thanks to the re-exports in toolkit/__init__.py, the short form works too:
print("toolkit.word_count:", toolkit.word_count("modules make code reusable"))  # 4

# __all__ declares the package's public API.
print("toolkit.__all__ =", toolkit.__all__)

# toolkit/report.py uses RELATIVE imports (from . import text). It's loaded
# lazily by the __getattr__ function in toolkit/__init__.py:
import sys

print("report loaded before access?", "toolkit.report" in sys.modules)   # False
print(toolkit.report.shape_report("Big Wheel", 5))                       # big-wheel: area 78.54
print("report loaded after access? ", "toolkit.report" in sys.modules)   # True


# =============================================================================
# 6. WHERE PYTHON LOOKS FOR MODULES (sys.path AND sys.modules)
# =============================================================================
print()
print("=" * 60)
print("6. Where Python looks: sys.path and sys.modules")
print("=" * 60)

# sys.path is the list of folders Python searches, in order. The FIRST entry
# is the folder of the script you ran - that's how `import greetings` worked.
print("first entry of sys.path ends with:", sys.path[0].replace("\\", "/").split("/")[-1])
print("number of search folders:", len(sys.path))

# GOTCHA: naming YOUR file random.py, math.py or json.py "shadows" the real
#         module - `import random` would load your file instead, because the
#         script's folder is searched first. Never reuse standard names.

# sys.modules caches every module already imported. A second `import` just
# returns the cached object - the module's code does NOT run again.
import greetings as greetings_again

print("same module object?", greetings_again is greetings)        # True
print("'greetings' in sys.modules?", "greetings" in sys.modules)  # True

# importlib lets you import by NAME at runtime (e.g. from a config file).
import importlib

json_module = importlib.import_module("json")
print("importlib loaded:", json_module.__name__, "->", json_module.dumps({"day": 19}))

# importlib.reload re-runs a module's code (handy in the REPL while editing).
reloaded = importlib.reload(greetings)
print("reload returns the same object:", reloaded is greetings)    # True


# =============================================================================
# 7. A QUICK TOUR OF THE STANDARD LIBRARY
# =============================================================================
print()
print("=" * 60)
print("7. Standard library tour")
print("=" * 60)

import os
import platform
import string
import textwrap
from collections import Counter
from datetime import date

print("math.factorial(6)   :", math.factorial(6))                  # 720
print("random.choice       :", random.choice(["rock", "paper", "scissors"]))
print("statistics.median   :", stats.median([3, 1, 4, 1, 5]))     # 3
print("date(2026, 1, 1)    :", date(2026, 1, 1).strftime("%A"))   # Thursday
print("Counter             :", Counter("mississippi").most_common(2))
print("string.ascii_lowercase[:5]:", string.ascii_lowercase[:5])  # abcde
print("textwrap.shorten    :", textwrap.shorten("The standard library is huge and useful", 25))
print("Path(__file__).name :", Path(__file__).name)                # lesson.py
print("os.sep              :", repr(os.sep))                       # '\\' on Windows, '/' elsewhere
print("platform.system()   :", platform.system())
# NOTE: Days 21-29 go deep on files, json, csv, datetime, re, collections...


# =============================================================================
# 8. PRO CORNER - how import really works
# =============================================================================
print()
print("=" * 60)
print("8. Pro corner")
print("=" * 60)

# PRO TIP: import = find a "spec" (finders) -> create + execute the module
#          (loaders) -> cache it in sys.modules -> bind the name.
import importlib.util

for name in ("sys", "json", "csv", "toolkit", "no_such_module_xyz"):
    spec = importlib.util.find_spec(name)
    if spec is None:
        print(f"{name:20} -> not found")
    else:
        origin = spec.origin or ""
        kind = "package" if spec.submodule_search_locations is not None else "module"
        where = origin if origin in ("built-in", "frozen") else Path(origin).name
        print(f"{name:20} -> {kind:7} origin={where}")

# PRO TIP: a module is just an object of type ModuleType. You can build one.
import types

fake = types.ModuleType("fake_config")
fake.DEBUG = True
sys.modules["fake_config"] = fake          # now `import fake_config` works!
import fake_config  # noqa: E402

print("fake_config.DEBUG =", fake_config.DEBUG)
del sys.modules["fake_config"]             # tidy up

# PRO TIP: compiled bytecode for IMPORTED modules is cached in __pycache__/
#          as .pyc files (named like greetings.cpython-311.pyc) so the next
#          import skips compiling. It's safe to delete and belongs in .gitignore.
print("cache file for greetings would be:",
      Path(importlib.util.cache_from_source("greetings.py")).as_posix())

# PRO TIP: circular imports (a imports b, b imports a) fail with
#          "partially initialized module" errors, because a module is placed
#          in sys.modules BEFORE its code finishes running. Fixes: move shared
#          code into a third module, import inside the function that needs
#          it, or `import a` (not `from a import x`) and access a.x later.

# PRO TIP: `python -X importtime -c "import json"` prints how long each import
#          takes - useful for speeding up CLI start-up times.


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- A module is a .py file; a package is a folder with __init__.py")
print("- import x / from x import y / import x as z - prefer explicit names")
print('- if __name__ == "__main__": keeps demo code out of imports')
print("- __all__ declares the public API; _names are private by convention")
print("- sys.path decides where Python looks; sys.modules caches imports")
print("- importlib imports by name at runtime; relative imports use dots")
print("\nNext up: Day 20 - Project: Contact Book. See you there!")
