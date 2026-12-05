# Day 04 - Strings

> **Phase 1 - Foundations** · ⏱️ ~60 min · Level: 🟢 Beginner

[⬅️ Day 03 - Operators](../Day-03-Operators/README.md) · [🏠 Course Home](../README.md) · [Day 05 - String Formatting & Input ➡️](../Day-05-String-Formatting-and-Input/README.md)

---

## 🎯 What you'll learn today

- Different ways to create strings: quotes, triple quotes, raw strings
- **Escape characters** like `\n`, `\t` and `\\`
- **Indexing** and **slicing** to grab parts of a string
- Why strings are **immutable** and what that means for you
- The most useful **string methods**: changing case, cleaning, searching, replacing, splitting and joining
- How to check what a string contains (`isdigit()`, `isalpha()`, ...)

---

## 📖 Lesson

### 1. Creating strings

A string (`str`) is a sequence of characters. Create one with single, double or
triple quotes:

```python
single = 'Hello'
double = "Hello"
empty = ""                       # a string with zero characters
multi = """This string
spans several
lines."""
```

Triple quotes (`"""` or `'''`) keep line breaks exactly as you type them.

### 2. Escape characters and raw strings

A backslash `\` starts an **escape sequence**, a special character you can't
easily type:

| Escape | Meaning |
|--------|---------|
| `\n` | new line |
| `\t` | tab |
| `\\` | a real backslash |
| `\'` / `\"` | a quote inside a string using the same quote |

```python
print("Name:\tAda\nAge:\t36")
print('It\'s fine')
print("C:\\Users\\ada")          # C:\Users\ada
```

A **raw string** (prefix `r`) treats backslashes as normal characters. It's
perfect for Windows paths and regular expressions (Day 25):

```python
print(r"C:\new\test")            # C:\new\test  (without r, \n and \t would be escapes!)
```

### 3. Indexing: one character at a time

Each character has a position number called an **index**, **starting at 0**.
Negative indexes count from the end:

```
 P   y   t   h   o   n
 0   1   2   3   4   5
-6  -5  -4  -3  -2  -1
```

```python
word = "Python"
print(word[0])     # P
print(word[5])     # n
print(word[-1])    # n  <- last character, no matter how long the string is
print(len(word))   # 6  <- len() counts characters
# word[6]          # IndexError: string index out of range
```

### 4. Slicing: grabbing a piece

`text[start:stop:step]` gives the characters from `start` **up to but not
including** `stop`:

```python
word = "Python"
print(word[0:2])    # Py
print(word[2:])     # thon     (leave stop out -> go to the end)
print(word[:4])     # Pyth     (leave start out -> start at the beginning)
print(word[-3:])    # hon      (the last three characters)
print(word[::2])    # Pto      (every 2nd character)
print(word[::-1])   # nohtyP   (step -1 -> reversed!)
```

> 💡 Think of the indexes as pointing **between** characters. `word[1:4]` takes
> everything between edge 1 and edge 4, which is 3 characters (`yth`).

### 5. Strings are immutable

You can't change a string in place:

```python
word = "Python"
# word[0] = "J"     # TypeError: 'str' object does not support item assignment
word = "J" + word[1:]   # build a NEW string instead
print(word)         # Jython
```

Every string method **returns a new string** and leaves the original alone, so
remember to store the result: `name = name.strip()`.

### 6. Combining strings

```python
first = "Ada"
last = "Lovelace"
print(first + " " + last)   # concatenation: Ada Lovelace
print("ha" * 3)             # repetition:   hahaha
print("Love" in last)       # membership:   True
```

### 7. Essential string methods

| Category | Method | Example | Result |
|----------|--------|---------|--------|
| Case | `upper()`, `lower()` | `"Hi".upper()` | `"HI"` |
| | `title()`, `capitalize()` | `"hello world".title()` | `"Hello World"` |
| | `swapcase()` | `"Hi".swapcase()` | `"hI"` |
| Cleaning | `strip()`, `lstrip()`, `rstrip()` | `"  hi  ".strip()` | `"hi"` |
| Searching | `find(sub)` | `"banana".find("n")` | `2` (-1 if missing) |
| | `index(sub)` | `"banana".index("n")` | `2` (error if missing) |
| | `count(sub)` | `"banana".count("a")` | `3` |
| | `startswith()`, `endswith()` | `"photo.jpg".endswith(".jpg")` | `True` |
| Changing | `replace(old, new)` | `"a-b-c".replace("-", "+")` | `"a+b+c"` |
| Splitting | `split(sep)` | `"a,b,c".split(",")` | `['a', 'b', 'c']` |
| Joining | `sep.join(items)` | `"-".join(["a", "b"])` | `"a-b"` |
| Checking | `isdigit()`, `isalpha()`, `isalnum()`, `isspace()` | `"123".isdigit()` | `True` |
| Aligning | `center(w)`, `ljust(w)`, `rjust(w)`, `zfill(w)` | `"7".zfill(3)` | `"007"` |

`split()` gives you a **list** (Day 9) and `join()` turns one back into a string.
You can **chain** methods, because each returns a string:

```python
messy = "   HeLLo WoRLD   "
print(messy.strip().lower().capitalize())   # Hello world
```

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `name.upper()` on its own line, then printing `name` | `name` is unchanged | Strings are immutable: `name = name.upper()` |
| `word[len(word)]` | `IndexError` | The last index is `len(word) - 1`, or just use `word[-1]` |
| `word[0] = "J"` | `TypeError` | Build a new string: `"J" + word[1:]` |
| `"C:\new\folder"` | `\n` becomes a new line! | Use a raw string `r"C:\new\folder"` or forward slashes |
| `text.find("x")` used as `True`/`False` | `-1` (not found) is truthy, and `0` (found at the start) is falsy | Use `"x" in text` for yes/no questions |
| `"Total: " + 5` | `TypeError` | `"Total: " + str(5)` or an f-string (Day 5) |
| Forgetting `stop` is exclusive | `"Python"[0:3]` is `"Pyt"`, not `"Pyth"` | Slices stop *before* the stop index |

---

## 🧠 Pro Corner

**Strings are sequences of Unicode code points.** `len("café")` is 4, but the
UTF-8 encoding is 5 bytes (`"café".encode("utf-8")`). `ord("é")` gives the code
point (233), and `chr(233)` goes back. Emoji and accented letters can also be
built from several code points ("e" plus a combining accent), so "user-perceived
characters" and `len()` can disagree. Use `unicodedata.normalize("NFC", s)` before
comparing text from different sources.

**Memory layout (PEP 393).** CPython stores each string with 1, 2 or 4 bytes per
character, depending on its widest character. An all-ASCII string uses 1 byte per
char, but a single emoji forces 4 bytes per char for the *whole* string. Check
with `sys.getsizeof()`.

**`casefold()` beats `lower()` for case-insensitive comparison.** `"Straße".lower()`
is `"straße"`, but `"Straße".casefold()` is `"strasse"`. It's the right tool for
matching user input across languages.

**Building strings in a loop:** `s += piece` creates a new string each time, so it
is O(n²) in theory. CPython has an optimisation that often resizes in place when
nothing else references `s`, but don't rely on it (PyPy doesn't have it). The idiom
is to collect pieces in a list and call `"".join(pieces)` once.

**Slicing never raises `IndexError`.** `"abc"[10:]` is `""`. Indexing does raise,
though: `"abc"[10]` fails. Slices also always return a **new** string, *except* the
full slice `s[:]`, which CPython returns as the same object (immutability makes
that safe).

**Underused methods:** `partition(sep)` splits once and always returns 3 parts
(`"key=value".partition("=")`). `removeprefix()` / `removesuffix()` (3.9+) remove
an exact prefix/suffix, unlike `strip()`, which removes *a set of characters*:
`"www.web.com".strip("w.")` mangles both ends, giving `"eb.com"`! `str.translate()`
with `str.maketrans()` does many single-character replacements in one fast pass.
`split()` with no argument splits on any run of whitespace and drops empty strings,
while `split(" ")` doesn't.

**Interning:** identifier-like string literals are interned automatically, which is
why dict lookups with string keys are fast (the hash is cached on the string
object, too).

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), write your code under each exercise, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Indexing | 🟢 |
| 2 | Slicing | 🟢 |
| 3 | Clean up messy text | 🟢 |
| 4 | Method explorer | 🟢 |
| 5 | Safe file names | 🟡 |
| 6 | Palindrome check | 🟡 |
| 7 | Initials | 🟡 |
| 8 | Mask a card number | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. Why are Python strings immutable, and what are the benefits?</b></summary>

Immutability makes strings **hashable** (usable as dict keys and set members),
**thread-safe** to share, and lets CPython **cache and intern** them. The cost is
that "modifying" a string always creates a new one.
</details>

<details>
<summary><b>Q2. How do you reverse a string?</b></summary>

`s[::-1]`, a slice with step -1. Alternatively `"".join(reversed(s))`. Both are O(n).
</details>

<details>
<summary><b>Q3. What is the difference between <code>find()</code> and <code>index()</code>?</b></summary>

Both return the position of the first match. When the substring is missing,
`find()` returns `-1`, while `index()` raises `ValueError`. Use `in` when you only
need a yes/no answer.
</details>

<details>
<summary><b>Q4. Why is <code>"".join(parts)</code> preferred over <code>+=</code> in a loop?</b></summary>

Each `+=` may copy the whole string built so far, which is O(n²) in total. `join()`
calculates the final size once and copies every piece once, which is O(n).
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can use escape characters and raw strings
- [ ] I can index and slice strings, including negative indexes and `[::-1]`
- [ ] I understand that string methods return **new** strings
- [ ] I know at least 10 string methods
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I can explain `casefold()` vs `lower()` and why `join()` is faster than `+=`

---

## 📚 Further reading

- [Text sequence type `str`](https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str)
- [All string methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [Unicode HOWTO](https://docs.python.org/3/howto/unicode.html)
- [String and bytes literals (escape sequences)](https://docs.python.org/3/reference/lexical_analysis.html#string-and-bytes-literals)
- [PEP 393 - Flexible string representation](https://peps.python.org/pep-0393/)

---

[⬅️ Day 03](../Day-03-Operators/README.md) · [🏠 Course Home](../README.md) · [Day 05 ➡️](../Day-05-String-Formatting-and-Input/README.md)
