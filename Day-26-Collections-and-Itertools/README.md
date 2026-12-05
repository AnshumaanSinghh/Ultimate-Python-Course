# Day 26 - Collections & Itertools

> **Phase 3 - Files, Errors & the Standard Library** · ⏱️ ~75 min · Level: 🟡 Intermediate

[⬅️ Day 25 - Regular Expressions](../Day-25-Regular-Expressions/README.md) · [🏠 Course Home](../README.md) · [Day 27 - Iterators & Generators ➡️](../Day-27-Iterators-and-Generators/README.md)

---

## 🎯 What you'll learn today

- Counting things in one line with `Counter`
- Grouping without `KeyError` using `defaultdict`
- Fast queues and "last N items" buffers with `deque`
- Readable records with `namedtuple`, plus `OrderedDict` and `ChainMap`
- Power tools from `itertools`: `chain`, `islice`, `product`, `combinations`, `groupby`, `accumulate`...
- Handy helpers in `math` and `random` (and why `secrets` exists)

---

## 📖 Lesson

The `collections` module gives you **specialised containers** that solve common
problems better than plain lists and dicts. `itertools` gives you **building
blocks for loops**. Both are written in C, so they're fast.

### 1. `Counter`: counting made easy

```python
from collections import Counter

votes = ["red", "blue", "red", "green", "red", "blue"]
tally = Counter(votes)
print(tally)                    # Counter({'red': 3, 'blue': 2, 'green': 1})
print(tally["red"])             # 3
print(tally["purple"])          # 0   <- missing keys count as 0, no KeyError!
print(tally.most_common(2))     # [('red', 3), ('blue', 2)]

letters = Counter("mississippi")
print(letters.most_common(1))   # [('i', 4)]  (ties: first seen wins)
```

### 2. `defaultdict`: dicts with automatic defaults

Grouping items with a normal dict needs an "is the key there yet?" check.
`defaultdict` creates the missing value for you:

```python
from collections import defaultdict

words = ["apple", "avocado", "banana", "blueberry", "cherry"]
by_letter = defaultdict(list)      # missing keys start as an empty list
for word in words:
    by_letter[word[0]].append(word)
print(dict(by_letter))
# {'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}
```

`defaultdict(int)` counts (missing = `0`), `defaultdict(set)` collects unique
items, and `defaultdict(list)` groups.

### 3. `deque`: a double-ended queue

A `deque` ("deck") adds and removes items at **both ends** quickly:

```python
from collections import deque

queue = deque(["Ana", "Ben"])
queue.append("Cy")          # join at the back
queue.appendleft("VIP")     # jump to the front
print(queue.popleft())      # 'VIP' - serve the front
print(queue)                # deque(['Ana', 'Ben', 'Cy'])

recent = deque(maxlen=3)    # keeps only the LAST 3 items
for page in ["home", "shop", "cart", "checkout"]:
    recent.append(page)
print(list(recent))         # ['shop', 'cart', 'checkout']
```

### 4. `namedtuple`: tuples with names

```python
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p.x, p.y)        # 3 4        - readable!
print(p[0])            # 3          - still a tuple
x, y = p               # unpacking works
print(p._replace(x=10))  # Point(x=10, y=4)  - a NEW tuple (immutable)
print(p._asdict())       # {'x': 3, 'y': 4}
```

### 5. `OrderedDict` and `ChainMap`

Since Python 3.7 normal dicts keep insertion order, so `OrderedDict` is mostly
needed for its extras: `move_to_end()` and order-sensitive equality.
`ChainMap` looks keys up in several dicts in order, which is great for
"command-line, then config file, then defaults" settings.

```python
from collections import ChainMap
defaults = {"theme": "light", "font": 12}
user = {"theme": "dark"}
settings = ChainMap(user, defaults)
print(settings["theme"], settings["font"])   # dark 12
```

### 6. `itertools`: loop superpowers

```python
from itertools import chain, islice, count, cycle, product, permutations, combinations, groupby, accumulate

list(chain([1, 2], [3], [4, 5]))          # [1, 2, 3, 4, 5]     - glue iterables together
list(islice(count(10, 5), 4))             # [10, 15, 20, 25]    - slice ANY iterable
list(islice(cycle("AB"), 5))              # ['A', 'B', 'A', 'B', 'A']
list(product("ab", [1, 2]))               # [('a', 1), ('a', 2), ('b', 1), ('b', 2)]
list(permutations("abc", 2))              # ordered pairs: ('a','b'), ('b','a'), ...
list(combinations("abc", 2))              # unordered: ('a','b'), ('a','c'), ('b','c')
list(accumulate([1, 2, 3, 4]))            # [1, 3, 6, 10]       - running totals
[(k, len(list(g))) for k, g in groupby("aaabcc")]   # [('a', 3), ('b', 1), ('c', 2)]
```

> ⚠️ `groupby` only groups **consecutive** equal items. Sort the data first if
> you want one group per key.

`itertools` functions are **lazy**: they produce items one at a time. Wrap them
in `list()` to see everything at once.

### 7. `math` and `random`

```python
import math, random

math.sqrt(16), math.ceil(2.1), math.floor(2.9)   # 4.0 3 2
math.isclose(0.1 + 0.2, 0.3)                     # True   (never compare floats with ==)
math.gcd(12, 18), math.prod([2, 3, 4])           # 6 24
math.comb(5, 2), math.dist((0, 0), (3, 4))       # 10 5.0

random.seed(42)                       # same seed -> same "random" numbers every run
random.randint(1, 6)                  # a dice roll (1 to 6 inclusive)
random.choice(["rock", "paper", "scissors"])
random.sample(range(1, 50), 6)        # 6 unique numbers
random.shuffle(cards)                 # shuffles a list IN PLACE
```

> 🔐 `random` is **predictable** by design. For passwords, tokens and anything
> security-related use the `secrets` module: `secrets.token_hex(16)`.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Using `list.insert(0, x)` / `list.pop(0)` as a queue | Slow (O(n)) on big lists | `deque.appendleft` / `deque.popleft` are O(1) |
| `groupby` on unsorted data | The same key appears in several groups | `sorted(data, key=...)` first, with the same key |
| Reading `defaultdict` "to check" a key | `d[key]` silently **creates** the key | Use `key in d` or `d.get(key)` |
| Re-using an `itertools` result | The second loop is empty (the iterator is exhausted) | Make a `list()` or call the function again |
| Expecting `random.shuffle` to return a list | It returns `None` (shuffles in place) | `random.sample(items, len(items))` for a shuffled copy |
| Using `random` for passwords/tokens | Predictable values | `secrets` module |
| Mutating a `namedtuple` field | `AttributeError: can't set attribute` | `p = p._replace(x=1)` |

---

## 🧠 Pro Corner

**`deque` internals.** A `deque` is a doubly-linked list of fixed-size blocks.
Appends and pops at either end are O(1), and `deque(maxlen=n)` makes a perfect
ring buffer. The trade-off is that indexing into the **middle** is O(n), while a
list's is O(1). A `list` is a dynamic array: `append`/`pop()` at the end are
amortised O(1), but `insert(0, x)` shifts every element. The lesson times both.
`collections.deque` is also thread-safe for `append`/`popleft`, which made it the
classic producer/consumer queue before `queue.Queue` (which wraps one).

**`Counter` is a multiset.** It supports `+`, `-` (drops counts ≤ 0), `&`
(min), `|` (max), `.total()` (3.10+), `.elements()`, and `subtract()` (keeps
negatives). `most_common(k)` uses `heapq.nlargest`, so it runs in O(n log k).
Comparing two `Counter`s is an O(n) anagram check.

**`namedtuple` vs alternatives.** `namedtuple` instances are as small as tuples
(no per-instance `__dict__`) and hashable. `typing.NamedTuple` adds type hints
with class syntax. `@dataclass` (Day 37) is mutable by default and more flexible.
Pick `namedtuple` for lightweight, immutable records such as rows and coordinates.

**`OrderedDict` still matters.** `move_to_end(key)` and `popitem(last=False)` make
an LRU cache easy to build. `OrderedDict` equality is order-sensitive, while
`dict` equality isn't.

**itertools recipes.** The docs contain a famous "recipes" section with ready-made
helpers. `batched` (chunks of n) became built-in to `itertools` in 3.12, and
`pairwise` arrived in 3.10. A sliding window with a `deque(maxlen=n)` is the
standard O(n) moving-average pattern. `itertools.tee` splits one iterator into
several but buffers the gap, so prefer `list()` if you'll consume everything anyway.

**Floating-point sums.** `sum([0.1] * 10)` is `0.9999999999999999`. `math.fsum`
tracks partial sums exactly and returns `1.0`. For money use `decimal.Decimal`
or integer cents.

**Reproducible randomness.** Use an independent generator, `rng = random.Random(seed)`,
instead of the global `random.seed()`, so libraries don't disturb each other's
sequences. The Mersenne Twister behind `random` can be predicted from 624 outputs,
which is why `secrets` uses the operating system's CSPRNG.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run `python exercises.py`.

| # | Exercise | Level |
|---|----------|-------|
| 1 | Top words with `Counter` | 🟢 |
| 2 | Group words by length with `defaultdict` | 🟢 |
| 3 | A `Point` namedtuple and distance | 🟢 |
| 4 | Last N lines with `deque` | 🟡 |
| 5 | Moving average | 🟡 |
| 6 | Run-length encoding with `groupby` | 🟡 |
| 7 | Chunk any iterable with `islice` | 🔴 |
| 8 | Anagram groups | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. Why use a <code>deque</code> instead of a list for a queue?</b></summary>

`list.pop(0)` and `list.insert(0, x)` are O(n) because every element shifts.
`deque.popleft()` and `appendleft()` are O(1). Use a list when you need fast
random access by index, and a deque when you add and remove at the ends.
</details>

<details>
<summary><b>Q2. What's the difference between <code>dict.setdefault</code> and <code>defaultdict</code>?</b></summary>

`d.setdefault(k, [])` builds the default object on **every** call (even when the
key exists), and you must remember to use it each time. `defaultdict(list)` calls
the factory only when a key is missing, and does it automatically on `d[k]`. The
catch: plain lookups also insert keys.
</details>

<details>
<summary><b>Q3. How would you find the 3 most common words in a large text?</b></summary>

`Counter(words).most_common(3)`. Counting is O(n) and `most_common(k)` uses a
heap, so it costs O(n log k). Normalise case and punctuation first, e.g. with
`re.findall(r"[a-z']+", text.lower())`.
</details>

<details>
<summary><b>Q4. Why does <code>itertools.groupby</code> sometimes return the same key twice?</b></summary>

It groups **consecutive** runs, like the Unix `uniq` command. To get one group per
key, sort by the same key function first. Alternatively, use a `defaultdict(list)`,
which doesn't need sorted input.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can count with `Counter` and group with `defaultdict`
- [ ] I know when a `deque` beats a list
- [ ] I can define and use a `namedtuple`
- [ ] I can use `chain`, `islice`, `combinations`, `groupby` and `accumulate`
- [ ] I seed `random` for reproducible results and use `secrets` for security
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges

---

## 📚 Further reading

- [`collections` - Container datatypes](https://docs.python.org/3/library/collections.html)
- [`itertools` - Functions creating iterators (see the Recipes section!)](https://docs.python.org/3/library/itertools.html)
- [`math` - Mathematical functions](https://docs.python.org/3/library/math.html)
- [`random`](https://docs.python.org/3/library/random.html) and [`secrets`](https://docs.python.org/3/library/secrets.html)
- [Python wiki - Time complexity of built-in types](https://wiki.python.org/moin/TimeComplexity)

---

[⬅️ Day 25](../Day-25-Regular-Expressions/README.md) · [🏠 Course Home](../README.md) · [Day 27 ➡️](../Day-27-Iterators-and-Generators/README.md)
