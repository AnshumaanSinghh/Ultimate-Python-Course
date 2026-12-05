# 📄 Python Cheat Sheet

A one-page reference for everything in the course. The **Day** column tells you
where each topic is taught in depth.

[🏠 Course Home](README.md)

---

## Basics · Days 1-5

```python
print("Hello", "World", sep=", ", end="!\n")   # Hello, World!
# This is a comment

name = "Ana"            # str
age = 25                # int
height = 1.68           # float
is_student = True       # bool
nothing = None          # NoneType

type(age)               # <class 'int'>
int("42"), float("3.5"), str(10), bool(0)   # conversions -> 42, 3.5, '10', False

7 / 2    # 3.5   true division
7 // 2   # 3     floor division
7 % 2    # 1     remainder (modulo)
2 ** 10  # 1024  power

f"{name} is {age} years old"        # f-string
f"{3.14159:.2f}"                    # '3.14'
f"{1234567:,}"                      # '1,234,567'
f"{'left':<10}|{'right':>10}"       # alignment
f"{age=}"                           # 'age=25'  (debug format)

answer = input("Your name? ")       # always returns a str
```

## Strings · Day 4

```python
s = "Hello, Python"
s[0], s[-1]          # 'H', 'n'
s[0:5], s[::-1]      # 'Hello', 'nohtyP ,olleH'
len(s)               # 13
s.lower(), s.upper(), s.title()
s.strip(), s.split(", "), ", ".join(["a", "b"])
s.replace("Hello", "Hi"), s.find("Py"), s.count("o")
s.startswith("He"), s.endswith("on"), "Py" in s
s.isdigit(), s.isalpha(), s.isalnum()
```

## Conditions & loops · Days 6-8

```python
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"

status = "adult" if age >= 18 else "minor"      # conditional expression

match command:                                   # Python 3.10+
    case "start":
        ...
    case "stop" | "quit":
        ...
    case _:
        ...

while count < 10:
    count += 1
    if count == 5:
        continue        # skip to the next iteration
    if count == 8:
        break           # leave the loop

for i in range(5): ...                           # 0 1 2 3 4
for i in range(2, 10, 2): ...                    # 2 4 6 8
for index, item in enumerate(items, start=1): ...
for a, b in zip(list_a, list_b): ...
```

## Collections · Days 9-13

```python
# list - ordered, mutable
nums = [3, 1, 2]
nums.append(4); nums.insert(0, 9); nums.extend([5, 6])
nums.pop(); nums.remove(9); nums.sort(); sorted(nums, reverse=True)
nums[1:3], nums.index(2), nums.count(3), len(nums)

# tuple - ordered, immutable
point = (3, 4)
x, y = point                 # unpacking
first, *rest = [1, 2, 3, 4]  # first=1, rest=[2, 3, 4]
a, b = b, a                  # swap

# dict - key -> value
user = {"name": "Ana", "age": 25}
user["email"] = "ana@example.com"
user.get("phone", "n/a")
for key, value in user.items(): ...
user.keys(), user.values(), user.pop("age"), user | {"admin": True}

# set - unique, unordered
tags = {"python", "code"}
tags.add("fun"); tags.discard("code")
a | b, a & b, a - b, a ^ b   # union, intersection, difference, symmetric diff

# comprehensions
squares = [n * n for n in range(10)]
evens = [n for n in nums if n % 2 == 0]
lookup = {word: len(word) for word in words}
unique_lengths = {len(word) for word in words}
total = sum(n * n for n in range(10))    # generator expression
```

## Functions · Days 14-18

```python
def greet(name, greeting="Hello"):
    """Return a greeting."""        # docstring
    return f"{greeting}, {name}!"

greet("Ana"); greet("Ana", greeting="Hi")

def total(*args, **kwargs): ...      # extra positional / keyword arguments
def f(pos_only, /, normal, *, kw_only): ...

def append_to(item, bucket=None):    # avoid the mutable-default trap
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

square = lambda x: x * x
sorted(people, key=lambda p: p["age"])
list(map(str.upper, words)); list(filter(str.isdigit, items))
any(n > 10 for n in nums); all(n > 0 for n in nums)

def make_counter():                  # closure
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment

from functools import lru_cache
@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
```

## Modules · Day 19

```python
import math
from pathlib import Path
from collections import Counter as C

if __name__ == "__main__":   # runs only when the file is executed directly
    main()
```

## Files, errors & data · Days 21-25

```python
from pathlib import Path
path = Path("notes.txt")
path.write_text("hi\n", encoding="utf-8")
text = path.read_text(encoding="utf-8")

with open("data.txt", "a", encoding="utf-8") as f:   # modes: r w a x b +
    f.write("line\n")

try:
    value = int(text)
except ValueError as error:
    print("Not a number:", error)
else:
    print("Parsed!")          # only if no exception
finally:
    print("Always runs")

class InsufficientFunds(Exception):
    pass
raise InsufficientFunds("balance too low")

import json, csv
json.dumps(obj, indent=2); json.loads(text)
csv.DictReader(file); csv.DictWriter(file, fieldnames=[...])

from datetime import datetime, timedelta, timezone
now = datetime.now(timezone.utc)
now.strftime("%Y-%m-%d %H:%M"); datetime.strptime("2026-12-02", "%Y-%m-%d")
now + timedelta(days=7)

import re
re.findall(r"\d+", "a1b22"), re.sub(r"\s+", " ", text)
m = re.search(r"(?P<user>\w+)@(?P<host>[\w.]+)", email); m.group("user")
```

## Standard library power tools · Days 26-29

```python
from collections import Counter, defaultdict, deque, namedtuple
Counter("banana").most_common(1)       # [('a', 3)]
groups = defaultdict(list)
queue = deque(maxlen=3)

import itertools
itertools.chain(a, b); itertools.groupby(data, key=...); itertools.combinations(items, 2)

def countdown(n):                       # generator
    while n > 0:
        yield n
        n -= 1

from functools import wraps
def timer(func):                        # decorator
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

from contextlib import contextmanager
@contextmanager
def opened(path):
    f = open(path, encoding="utf-8")
    try:
        yield f
    finally:
        f.close()
```

## Object-oriented Python · Days 31-37

```python
class Account:
    interest_rate = 0.02                     # class attribute

    def __init__(self, owner, balance=0):
        self.owner = owner                   # instance attributes
        self._balance = balance              # "internal" by convention

    @property
    def balance(self):                       # read like an attribute
        return self._balance

    def deposit(self, amount):               # method
        self._balance += amount

    @classmethod
    def from_string(cls, text): ...          # alternative constructor

    @staticmethod
    def validate(amount): ...                # utility, no self/cls

    def __repr__(self):
        return f"Account({self.owner!r}, {self._balance})"

class Savings(Account):                       # inheritance
    def deposit(self, amount):
        super().deposit(amount * 1.01)

from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): ...

from dataclasses import dataclass, field
@dataclass(frozen=True, order=True)
class Point:
    x: float
    y: float = 0.0
    tags: list = field(default_factory=list)

from enum import Enum, auto
class Color(Enum):
    RED = auto()
    GREEN = auto()
```

## Professional Python · Days 39-49

```python
def mean(values: list[float]) -> float | None: ...      # type hints

# python -m venv .venv  ->  .venv\Scripts\activate (Windows) | source .venv/bin/activate
# pip install -r requirements.txt   |   pip freeze > requirements.txt

import unittest
class TestMath(unittest.TestCase):
    def test_add(self):
        self.assertEqual(1 + 1, 2)
# python -m unittest     |     python -m pytest

import logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
log = logging.getLogger(__name__)
log.info("Loaded %d rows", count)
breakpoint()            # drop into the debugger

from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor() as pool:
    results = list(pool.map(download, urls))

import asyncio
async def main():
    results = await asyncio.gather(fetch(1), fetch(2))
asyncio.run(main())

import sqlite3
with sqlite3.connect("app.db") as conn:
    conn.execute("INSERT INTO users (name) VALUES (?)", (name,))   # always use ?

import argparse
parser = argparse.ArgumentParser()
parser.add_argument("path"); parser.add_argument("--verbose", action="store_true")

import timeit
timeit.timeit("sum(range(100))", number=10_000)
# python -m cProfile -s cumtime script.py
```

## Big-O of everyday operations · Day 49

| Operation | list | dict / set |
|-----------|------|------------|
| Index / key lookup | O(1) | O(1) average |
| `x in container` | O(n) | O(1) average |
| Append / add | O(1) amortised | O(1) average |
| Insert / delete at start | O(n) (use `deque`) | n/a |
| Sort | O(n log n) | n/a |

---

[🏠 Course Home](README.md)
