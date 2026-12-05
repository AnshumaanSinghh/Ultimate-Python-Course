# Day 09 - Lists

> **Phase 1 - Foundations** · ⏱️ ~60 min · Level: 🟢 Beginner

[⬅️ Day 08 - For Loops & Range](../Day-08-For-Loops-and-Range/README.md) · [🏠 Course Home](../README.md) · [Day 10 - Tuples & Unpacking ➡️](../Day-10-Tuples-and-Unpacking/README.md)

---

## 🎯 What you'll learn today

- How to create a **list** and why lists are Python's most-used collection
- How to read items with **indexing** and **slicing** (including negative indexes)
- How to change a list: `append`, `insert`, `extend`, `remove`, `pop`, `clear`
- How to search and count: `in`, `index()`, `count()`, `len()`, `min()`, `max()`, `sum()`
- How to **sort** with `sort()` and `sorted()` (and the difference between them)
- What **mutability** means, and why `b = a` does *not* copy a list
- **Shallow** vs **deep** copies

---

## 📖 Lesson

### 1. Creating lists

A **list** is an ordered collection of values inside square brackets, separated
by commas. Think of it as a numbered shelf: each slot holds one item.

```python
fruits = ["apple", "banana", "cherry"]
numbers = [10, 20, 30, 40]
mixed = ["Ana", 25, True, 3.5]     # lists can mix types (but usually don't)
empty = []                          # an empty list
letters = list("abc")               # ['a', 'b', 'c'] - list() turns an iterable into a list
print(len(fruits))                  # 3
```

### 2. Indexing and slicing

Lists use the same indexing and slicing rules you learned for strings on Day 4.
Positions start at **0**. Negative indexes count from the end.

```python
fruits = ["apple", "banana", "cherry", "date"]
print(fruits[0])      # apple
print(fruits[-1])     # date
print(fruits[1:3])    # ['banana', 'cherry']   (stop index is NOT included)
print(fruits[::-1])   # ['date', 'cherry', 'banana', 'apple']
```

Reading past the end raises an error: `fruits[10]` gives `IndexError: list index out of range`.
Slices never raise an error. `fruits[2:100]` just returns what's there.

### 3. Lists are mutable

Unlike strings, lists can be **changed in place**:

```python
fruits[0] = "avocado"         # replace one item
fruits[1:3] = ["blueberry"]   # replace a slice (it can even change the length!)
print(fruits)                 # ['avocado', 'blueberry', 'date']
```

### 4. Adding and removing items

| Method | What it does | Example |
|--------|--------------|---------|
| `append(x)` | Add `x` to the **end** | `nums.append(5)` |
| `insert(i, x)` | Insert `x` **before** position `i` | `nums.insert(0, 99)` |
| `extend(iterable)` | Add **every** item from another collection | `nums.extend([6, 7])` |
| `remove(x)` | Remove the **first** item equal to `x` (error if missing) | `nums.remove(99)` |
| `pop()` / `pop(i)` | Remove **and return** the last item / item at `i` | `last = nums.pop()` |
| `clear()` | Remove everything | `nums.clear()` |
| `del nums[i]` | Delete by position or slice (a statement, not a method) | `del nums[0]` |

```python
tasks = ["email"]
tasks.append("code")           # ['email', 'code']
tasks.insert(0, "coffee")      # ['coffee', 'email', 'code']
tasks.extend(["lunch", "gym"]) # ['coffee', 'email', 'code', 'lunch', 'gym']
done = tasks.pop(0)            # done = 'coffee'
tasks.remove("gym")            # ['email', 'code', 'lunch']
```

### 5. Searching, counting and maths

```python
scores = [70, 85, 90, 85, 60]
print(85 in scores)        # True   - membership test
print(scores.index(85))    # 1      - position of the FIRST match
print(scores.count(85))    # 2
print(len(scores), min(scores), max(scores), sum(scores))   # 5 60 90 390
print(sum(scores) / len(scores))                            # 78.0 (the average)
```

### 6. Sorting

```python
nums = [3, 1, 2]
nums.sort()                   # sorts IN PLACE, returns None
print(nums)                   # [1, 2, 3]

original = [3, 1, 2]
new = sorted(original)        # returns a NEW sorted list, original untouched
print(original, new)          # [3, 1, 2] [1, 2, 3]

nums.sort(reverse=True)       # [3, 2, 1]
words = ["banana", "Apple", "cherry"]
print(sorted(words, key=str.lower))   # ['Apple', 'banana', 'cherry'] - case-insensitive
nums.reverse()                # reverses in place (no sorting)
```

### 7. Looping over lists

```python
for fruit in fruits:
    print(fruit)

for position, fruit in enumerate(fruits, start=1):
    print(position, fruit)

# Build a new list with a loop: the "accumulator" pattern
squares = []
for n in range(1, 6):
    squares.append(n * n)     # [1, 4, 9, 16, 25]
```

### 8. Names, references and copies

A variable doesn't *contain* a list. It's a **name pointing at** a list.
`b = a` makes a second name for the **same** list:

```python
a = [1, 2, 3]
b = a          # NOT a copy!
b.append(4)
print(a)       # [1, 2, 3, 4]  <- a changed too
```

To get an independent copy, use `a.copy()`, `list(a)` or `a[:]`:

```python
c = a.copy()
c.append(5)
print(a)       # [1, 2, 3, 4]  <- unchanged
```

These are **shallow** copies: the new list holds the *same* inner objects. For lists
of lists, use `copy.deepcopy()` (see the Pro Corner).

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `nums = nums.sort()` | `nums` becomes `None` because `sort()` returns `None` | Use `nums.sort()` alone, or `nums = sorted(nums)` |
| `fruits[len(fruits)]` | `IndexError`. The last index is `len - 1` | Use `fruits[-1]` |
| `b = a` to "copy" | Changing `b` also changes `a` | `b = a.copy()` |
| `nums.append([6, 7])` to add two items | Adds ONE item, a nested list: `[..., [6, 7]]` | `nums.extend([6, 7])` |
| `nums.remove(99)` when 99 isn't there | `ValueError` | Check `if 99 in nums:` first |
| Removing items while looping over the same list | Items get skipped | Loop over a copy (`for x in nums[:]`) or build a new list |
| `grid = [[0] * 3] * 3` | All three rows are the **same** list | `grid = [[0] * 3 for _ in range(3)]` (Day 13) |

---

## 🧠 Pro Corner

**A list is a dynamic array of pointers.** In CPython a list stores a contiguous
array of *references* (pointers) to objects, plus its length and allocated capacity.
That's why:

| Operation | Time complexity |
|-----------|-----------------|
| `lst[i]`, `lst[i] = x`, `len(lst)` | O(1) |
| `append(x)`, `pop()` | O(1) **amortised** |
| `insert(0, x)`, `pop(0)`, `remove(x)` | O(n) (everything after shifts) |
| `x in lst`, `index(x)`, `count(x)` | O(n) (linear scan) |
| `sort()` | O(n log n) (Timsort, and **stable**) |

**Over-allocation.** When an `append` overflows the capacity, CPython allocates
roughly 12.5% extra room (plus a small constant). Most appends therefore don't
need to reallocate, which makes `append` *amortised* O(1). You can watch the capacity
jump with `sys.getsizeof`:

```python
import sys
lst = []
for i in range(10):
    lst.append(i)
    print(len(lst), sys.getsizeof(lst))   # size grows in steps, not every time
```

**Need fast pops from the left?** Use `collections.deque` (Day 26). Its `appendleft`
and `popleft` are O(1).

**The `[[0] * 3] * 3` trap.** `*` repeats *references*, so every row is the same
list object:

```python
grid = [[0] * 3] * 3
grid[0][0] = 1
print(grid)                     # [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
print(grid[0] is grid[1])       # True
```

**Shallow vs deep copy.** `copy()`, `list(x)` and `x[:]` copy only the outer list.
`copy.deepcopy()` recursively copies nested containers and keeps shared references
and cycles intact through its `memo` dictionary.

**Timsort is stable.** Items that compare equal keep their original order, so you can
sort by several keys in passes: sort by the secondary key first, then by the primary.
`key=` functions are called once per item (decorate-sort-undecorate under the hood),
so they are cheap.

**`sorted()` accepts any iterable** (strings, sets, dict keys, generators) and always
returns a list. `list.sort()` exists only on lists and avoids making a copy.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), write your code under each exercise, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Make a shopping list | 🟢 |
| 2 | First, last and middle | 🟢 |
| 3 | Update the list | 🟢 |
| 4 | Score statistics | 🟢 |
| 5 | Keep only the evens | 🟡 |
| 6 | Sorted without changing the original | 🟡 |
| 7 | Remove duplicates, keep order | 🟡 |
| 8 | Rotate a list | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What's the difference between <code>list.sort()</code> and <code>sorted()</code>?</b></summary>

`list.sort()` sorts the list **in place** and returns `None`. It only exists on lists.
`sorted(iterable)` works on **any** iterable and returns a **new** list, leaving the
original unchanged. Both accept `key=` and `reverse=`, and both are stable (Timsort).
</details>

<details>
<summary><b>Q2. What is the time complexity of <code>append</code> vs <code>insert(0, x)</code>?</b></summary>

`append` is amortised O(1) because of over-allocation. `insert(0, x)` is O(n) because
every existing pointer must shift one slot to the right. For queue-like behaviour use
`collections.deque`.
</details>

<details>
<summary><b>Q3. Explain shallow vs deep copy.</b></summary>

A shallow copy creates a new outer container that holds **references to the same**
inner objects. Mutating a nested list shows up in both. A deep copy (`copy.deepcopy`)
recursively copies the inner objects too, so the two structures are fully independent.
</details>

<details>
<summary><b>Q4. Why does <code>[[0] * 3] * 3</code> behave strangely?</b></summary>

The `*` operator repeats the *reference* to the inner list three times, so all three
"rows" are the same object. Build each row separately:
`[[0] * 3 for _ in range(3)]`.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can index and slice a list, including negative indexes
- [ ] I know the difference between `append` and `extend`, and `remove` and `pop`
- [ ] I know why `sort()` returns `None`
- [ ] I can explain why `b = a` doesn't copy a list
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenge and watched `sys.getsizeof` grow in steps

---

## 📚 Further reading

- [Tutorial - More on lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)
- [Sequence types - list](https://docs.python.org/3/library/stdtypes.html#lists)
- [Sorting HOW TO](https://docs.python.org/3/howto/sorting.html)
- [The `copy` module](https://docs.python.org/3/library/copy.html)
- [Python FAQ - How are lists implemented?](https://docs.python.org/3/faq/design.html#how-are-lists-implemented-in-cpython)

---

[⬅️ Day 08](../Day-08-For-Loops-and-Range/README.md) · [🏠 Course Home](../README.md) · [Day 10 ➡️](../Day-10-Tuples-and-Unpacking/README.md)
