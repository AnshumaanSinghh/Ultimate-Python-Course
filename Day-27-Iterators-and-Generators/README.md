# Day 27 - Iterators & Generators

> **Phase 3 - Files, Errors & the Standard Library** · ⏱️ ~75 min · Level: 🟡 Intermediate

[⬅️ Day 26 - Collections & Itertools](../Day-26-Collections-and-Itertools/README.md) · [🏠 Course Home](../README.md) · [Day 28 - Decorators ➡️](../Day-28-Decorators/README.md)

---

## 🎯 What you'll learn today

- The difference between an **iterable** and an **iterator**
- How `iter()`, `next()` and `StopIteration` power every `for` loop
- Writing **generator functions** with `yield`
- **Generator expressions** and **lazy evaluation** (and the memory they save)
- Building data **pipelines** and infinite sequences
- Delegating to another generator with `yield from`

---

## 📖 Lesson

### 1. Iterables vs iterators

- An **iterable** is anything you can loop over: lists, strings, dicts, files, `range`...
- An **iterator** is the object that actually *walks* through it, one item at a time,
  and remembers where it is.

`iter(iterable)` gives you an iterator. `next(iterator)` gets the next item.
When there's nothing left, `next()` raises `StopIteration`.

```python
colours = ["red", "green"]
it = iter(colours)
print(next(it))   # red
print(next(it))   # green
print(next(it))   # StopIteration!
```

Think of a book (the iterable) and a bookmark (the iterator). Many bookmarks can
be in the same book, and each remembers its own page.

### 2. What a `for` loop really does

```python
for colour in colours:
    print(colour)
```

is, behind the scenes:

```python
it = iter(colours)
while True:
    try:
        colour = next(it)
    except StopIteration:
        break
    print(colour)
```

That's the **iterator protocol**: an object with `__iter__()` (returns the
iterator) and `__next__()` (returns the next item or raises `StopIteration`).

### 3. Iterators are one-shot

```python
it = iter([1, 2, 3])
print(list(it))   # [1, 2, 3]
print(list(it))   # []   <- the iterator is exhausted
```

Lists can be looped over again because each `for` calls `iter()` and gets a
**fresh** iterator. Iterators themselves can't be rewound.

### 4. Generator functions: `yield`

Writing an iterator class by hand is wordy. A **generator function** is the
easy way. Use `yield` instead of `return`:

```python
def countdown(n):
    while n > 0:
        yield n        # hand back a value and PAUSE here
        n -= 1         # continue from here on the next next()

for number in countdown(3):
    print(number)      # 3, 2, 1
```

Calling `countdown(3)` doesn't run the body. It returns a **generator object**.
Each `next()` runs the code until the next `yield`, then freezes it, keeping all
its local variables, until you ask again.

### 5. Generator expressions and lazy evaluation

Like a list comprehension, but with **round brackets**:

```python
squares_list = [x * x for x in range(1_000_000)]   # builds ALL million values now
squares_gen  = (x * x for x in range(1_000_000))   # builds NOTHING yet

print(sum(x * x for x in range(1_000_000)))        # brackets can be dropped inside a call
```

The generator computes each value **only when asked**. That's **lazy evaluation**.
It uses almost no memory and can even be infinite.

### 6. Pipelines and infinite generators

Generators chain together like an assembly line, and each item flows through
every step before the next one starts:

```python
def read_lines(lines):
    for line in lines:
        yield line.strip()

def non_empty(lines):
    for line in lines:
        if line:
            yield line

def numbers():          # infinite!
    n = 1
    while True:
        yield n
        n += 1
```

Use `itertools.islice`, `zip` or `break` to take only what you need from an
infinite generator.

### 7. `yield from`

`yield from other` yields every item from another iterable or generator. It's
perfect for recursion:

```python
def flatten(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)    # hand over to the inner generator
        else:
            yield item

list(flatten([1, [2, [3, 4]], 5]))      # [1, 2, 3, 4, 5]
```

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Looping over the same generator twice | The second loop does nothing | Recreate it, or store `list(gen)` if you need it twice |
| Calling `len()` on a generator | `TypeError: object of type 'generator' has no len()` | Count while looping, or convert to a list |
| Indexing a generator `gen[0]` | `TypeError: 'generator' object is not subscriptable` | `next(gen)` or `itertools.islice` |
| Expecting the function body to run on call | Nothing happens, not even prints | Iterate it (`for`, `list()`, `next()`) |
| `list()` on an infinite generator | Program hangs and eats memory | `islice(gen, n)` |
| `return value` in a generator to send a result | The value is hidden inside `StopIteration` | `yield` results. Read `return` values via `yield from`. |
| Checking `if gen:` for emptiness | Always `True` | Use `next(gen, None)` with a sentinel |

---

## 🧠 Pro Corner

**Frame suspension.** A generator object holds a suspended **frame**: its local
variables, the instruction pointer and the evaluation stack. `next()` resumes that
frame, which is why generators are so cheap. You can inspect them with
`gen.gi_frame`, `gen.gi_running` and `inspect.getgeneratorstate(gen)`
(`GEN_CREATED`, `GEN_SUSPENDED`, `GEN_RUNNING`, `GEN_CLOSED`).

**`send()`, `throw()`, `close()`.** `yield` is an *expression*. `value = yield x`
receives whatever the caller passes with `gen.send(value)`, which turns the
generator into a simple coroutine. The first call must be `next(gen)` or
`gen.send(None)` to "prime" it. `gen.throw(exc)` raises an exception *at* the
paused `yield`. `gen.close()` raises `GeneratorExit` there so `finally:` blocks
run, which is how generators clean up resources. This machinery is the ancestor
of `async`/`await` (Day 45).

**Return values.** `return value` inside a generator becomes
`StopIteration(value)`. `result = yield from sub()` captures it, and that is how
sub-generators report results.

**PEP 479.** Since Python 3.7, a `StopIteration` raised *inside* a generator body is
converted to `RuntimeError`, so a stray `next()` can't silently end your
generator early. Use `next(it, default)` inside generators.

**Memory.** `sys.getsizeof([x for x in range(10**6)])` is about 8 MB. The
equivalent generator expression is about 200 bytes. Generators process files
larger than RAM line by line because file objects are lazy iterators too.

**Iterables vs iterators in APIs.** A function that loops over its input
*twice* (say, to compute a mean and then a variance) breaks silently when given a
generator. Either document "requires a sequence", call `list()` once at the top,
or use `itertools.tee`.

**Performance.** Generator expressions add a small per-item overhead compared
with list comprehensions. For small data a list can be *faster*. Choose a
generator for memory, laziness or infinite streams, not for raw speed.

**`__iter__` returning `self`.** Iterators must also be iterable (`iter(it) is it`).
Containers should return a *new* iterator from `__iter__` each time, otherwise
nested loops over the same object interfere. Writing `__iter__` as a generator
method (`def __iter__(self): yield from self._items`) is the idiomatic shortcut.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run `python exercises.py`.

| # | Exercise | Level |
|---|----------|-------|
| 1 | Take the first N with `next()` | 🟢 |
| 2 | Countdown generator | 🟢 |
| 3 | Squares generator expression | 🟢 |
| 4 | Infinite Fibonacci | 🟡 |
| 5 | Cleaning pipeline | 🟡 |
| 6 | Flatten with `yield from` | 🟡 |
| 7 | Running average with `send()` | 🔴 |
| 8 | Round-robin interleave | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What's the difference between an iterable and an iterator?</b></summary>

An iterable implements `__iter__()` and can produce iterators (lists, dicts,
strings). An iterator implements `__next__()` (plus `__iter__` returning itself),
tracks position, and is exhausted after one pass. Every iterator is iterable, but
not every iterable is an iterator.
</details>

<details>
<summary><b>Q2. What does <code>yield</code> do?</b></summary>

It turns a function into a generator function. Calling it returns a generator
object without running the body. Each `next()` runs until the next `yield`,
returns that value, and suspends the function with its state intact. When the
function ends, `StopIteration` is raised.
</details>

<details>
<summary><b>Q3. List comprehension or generator expression: when would you choose each?</b></summary>

Use a list when you need the results more than once, need `len()`/indexing, or the
data is small (it can be slightly faster). Use a generator for large or infinite
data, for streaming into aggregations like `sum()`/`any()`, or to short-circuit
early, because it's lazy and uses constant memory.
</details>

<details>
<summary><b>Q4. What is <code>yield from</code> used for?</b></summary>

It delegates to a sub-iterator: it yields all of its values, forwards `send()`
and `throw()` calls to it, and evaluates to the sub-generator's `return` value.
It's commonly used for recursive generators and for composing generators.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can explain iterable vs iterator and how a `for` loop uses `iter()`/`next()`
- [ ] I can write a generator function with `yield`
- [ ] I know when to use a generator expression instead of a list
- [ ] I can use `yield from` for recursion
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges and understand `send()`

---

## 📚 Further reading

- [Iterator types](https://docs.python.org/3/library/stdtypes.html#iterator-types)
- [Generators - the Python Tutorial](https://docs.python.org/3/tutorial/classes.html#generators)
- [Functional Programming HOWTO - iterators and generators](https://docs.python.org/3/howto/functional.html#iterators)
- [PEP 255 - Simple Generators](https://peps.python.org/pep-0255/) · [PEP 380 - `yield from`](https://peps.python.org/pep-0380/) · [PEP 479](https://peps.python.org/pep-0479/)

---

[⬅️ Day 26](../Day-26-Collections-and-Itertools/README.md) · [🏠 Course Home](../README.md) · [Day 28 ➡️](../Day-28-Decorators/README.md)
