# Day 25 - Regular Expressions

> **Phase 3 - Files, Errors & the Standard Library** · ⏱️ ~75 min · Level: 🟡 Intermediate

[⬅️ Day 24 - Dates & Times](../Day-24-Dates-and-Times/README.md) · [🏠 Course Home](../README.md) · [Day 26 - Collections & Itertools ➡️](../Day-26-Collections-and-Itertools/README.md)

---

## 🎯 What you'll learn today

- What regular expressions ("regex") are and when to use them (and when not to)
- Why regex patterns are written as **raw strings** (`r"..."`)
- The building blocks: character classes, anchors, quantifiers
- `re.search`, `re.match`, `re.fullmatch`, `re.findall`, `re.finditer`, `re.sub`, `re.split`
- Capturing **groups**, including **named groups**
- Flags like `re.IGNORECASE` and `re.VERBOSE`, plus validating and extracting real data

---

## 📖 Lesson

### 1. What is a regular expression?

A regular expression is a tiny **pattern language** for describing text.
"Three digits, a dash, four digits" becomes `\d{3}-\d{4}`. Python's `re`
module searches text for those patterns.

```python
import re

text = "Call 555-1234 or 555-9876"
print(re.findall(r"\d{3}-\d{4}", text))   # ['555-1234', '555-9876']
```

> **Use string methods first.** `"@" in email`, `.startswith()` and `.split()`
> are faster and clearer for simple jobs. Reach for regex when the shape of the
> text matters.

### 2. Raw strings: `r"..."`

Regex uses backslashes a lot (`\d`, `\b`). Normal Python strings *also* treat
backslashes specially (`"\b"` is a backspace character!). Prefix patterns with
`r` so Python leaves the backslashes alone:

```python
print(len("\b"))    # 1  - a backspace character
print(len(r"\b"))   # 2  - a backslash and a b, which is what regex wants
```

### 3. Building blocks

| Pattern | Matches |
|---------|---------|
| `abc` | the literal text "abc" |
| `.` | any character except a new line |
| `\d` / `\D` | a digit / a non-digit |
| `\w` / `\W` | a "word" character (letter, digit, `_`) / anything else |
| `\s` / `\S` | whitespace (space, tab, new line) / non-whitespace |
| `[aeiou]` | any **one** of these characters |
| `[a-z0-9]` | a range of characters |
| `[^0-9]` | any character **except** these |
| `^` / `$` | start / end of the string (or of each line with `re.MULTILINE`) |
| `\b` | a word **boundary** (edge between `\w` and `\W`) |
| `a\|b` | `a` **or** `b` |
| `\.` | a literal dot (escape special characters with `\`) |

### 4. Quantifiers: how many?

| Quantifier | Meaning |
|------------|---------|
| `*` | 0 or more |
| `+` | 1 or more |
| `?` | 0 or 1 (optional) |
| `{3}` | exactly 3 |
| `{2,4}` | between 2 and 4 |
| `{2,}` | 2 or more |

Quantifiers are **greedy**: they grab as much as possible. Add `?` to make them
**lazy** (as little as possible):

```python
html = "<b>bold</b> and <i>italic</i>"
re.findall(r"<.+>", html)    # ['<b>bold</b> and <i>italic</i>']   greedy
re.findall(r"<.+?>", html)   # ['<b>', '</b>', '<i>', '</i>']       lazy
```

### 5. `search`, `match`, `fullmatch`

| Function | Looks for a match... |
|----------|---------------------|
| `re.search(p, s)` | **anywhere** in the string |
| `re.match(p, s)` | only at the **start** |
| `re.fullmatch(p, s)` | covering the **whole** string (best for validation) |

They return a **match object** (or `None` if there's no match):

```python
m = re.search(r"\d+", "Order 66 shipped")
if m:                         # always check for None first!
    print(m.group())          # '66'
    print(m.start(), m.end()) # 6 8
```

### 6. Groups: capturing parts

Parentheses capture parts of the match:

```python
m = re.search(r"(\d{4})-(\d{2})-(\d{2})", "Due: 2026-12-02")
print(m.group(1), m.groups())   # 2026 ('2026', '12', '02')
```

**Named groups** `(?P<name>...)` are far more readable:

```python
m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})", "Due: 2026-12")
print(m["year"], m.groupdict())   # 2026 {'year': '2026', 'month': '12'}
```

`(?:...)` groups **without** capturing, which is useful for applying a quantifier
to several characters: `(?:ha)+` matches "hahaha".

### 7. `findall`, `finditer`, `sub`, `split`

```python
re.findall(r"#(\w+)", "I love #python and #regex")   # ['python', 'regex'] (the group only)
for m in re.finditer(r"\d+", "a1 b22 c333"):          # match objects, one at a time
    print(m.group(), m.start())
re.sub(r"\s+", " ", "too    many   spaces")          # 'too many spaces'
re.sub(r"(\w+)@", r"***@", "ana@example.com")         # '***@example.com'
re.split(r"[,;]\s*", "a, b;c,  d")                    # ['a', 'b', 'c', 'd']
```

`re.sub` can also take a **function**, which receives each match and returns
the replacement text.

### 8. Flags

```python
re.findall(r"python", "Python PYTHON python", flags=re.IGNORECASE)  # all three
re.findall(r"^\w+", "one\ntwo\nthree", flags=re.MULTILINE)          # ['one', 'two', 'three']
```

`re.VERBOSE` lets you spread a pattern over lines with comments:

```python
phone = re.compile(r"""
    \(?(\d{3})\)?   # area code, optional brackets
    [\s.-]?         # optional separator
    (\d{3})         # first three digits
    [\s.-]?
    (\d{4})         # last four digits
""", re.VERBOSE)
```

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Forgetting the `r` prefix | `"\b"` becomes a backspace and the pattern silently fails | Always write `r"..."` |
| Using `match` to validate | `re.match(r"\d+", "123abc")` succeeds | Use `fullmatch` |
| Calling `.group()` without checking | `AttributeError: 'NoneType' object has no attribute 'group'` | `if m:` first |
| Unescaped `.` | `r"3.14"` also matches "3x14" | `r"3\.14"` or `re.escape(...)` |
| Greedy `.*` grabs too much | One giant match instead of several | Lazy `.*?` or a negated class like `[^>]*` |
| `findall` with groups returning tuples | You expected whole matches | Use `(?:...)` or `finditer` + `.group()` |
| Parsing HTML/JSON with regex | Breaks on nesting and edge cases | Use `html.parser` or `json` |

---

## 🧠 Pro Corner

**Compiled patterns and caching.** `re.compile(pattern)` returns a `Pattern`
object you can reuse. The module-level functions (`re.search` etc.) also cache
compiled patterns internally (a few hundred of them), so for a handful of patterns the
speed difference is small. Compile anyway for readability, and to give
patterns names: `EMAIL_RE = re.compile(...)`.

**Catastrophic backtracking (ReDoS).** Python's regex engine is a *backtracking*
engine. Nested quantifiers like `(a+)+$` can take **exponential** time on input
that almost matches (`"aaaaaaaaaaaaaaaaaaaaaaaa!"`). Attackers use this for
denial-of-service attacks. Avoid nested quantifiers over the same characters,
prefer specific classes (`[^,]*`) over `.*`, and cap input length. Python 3.11
added **atomic groups** `(?>...)` and **possessive quantifiers** `a++`, which
never backtrack.

**Lookarounds** match a position without consuming characters:

| Syntax | Meaning |
|--------|---------|
| `(?=...)` | followed by |
| `(?!...)` | not followed by |
| `(?<=...)` | preceded by (fixed width) |
| `(?<!...)` | not preceded by |

`re.sub(r"(?<=\d)(?=(\d{3})+$)", ",", "1234567")` gives `'1,234,567'`. Password
rules are often written as several lookaheads: `^(?=.*\d)(?=.*[A-Z]).{8,}$`.

**Unicode by default.** In Python 3, `\d` matches *any* Unicode digit (such as
Arabic-Indic "٣"), and `\w` matches accented letters. Pass `re.ASCII` when you
truly mean `[0-9]`. For case-insensitive matching across languages,
`str.casefold()` is more thorough than `re.IGNORECASE` alone.

**`re.escape(user_text)`** makes user input safe to embed in a pattern.

**Know when to stop.** Email validation by regex is a famous rabbit hole. A
"reasonable" pattern plus a confirmation email beats a 6,000-character RFC 5322
regex. For structured formats use real parsers (`ipaddress`, `urllib.parse`,
`email.utils`, `datetime.strptime`).

**The third-party `regex` module** is a drop-in superset with fuzzy matching,
variable-width lookbehind and better Unicode support. Python's built-in `re`
covers most needs.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run `python exercises.py`.

| # | Exercise | Level |
|---|----------|-------|
| 1 | Extract all numbers | 🟢 |
| 2 | Validate a PIN | 🟢 |
| 3 | Find hashtags | 🟢 |
| 4 | Normalise whitespace | 🟡 |
| 5 | Parse a log line with named groups | 🟡 |
| 6 | Mask email addresses | 🟡 |
| 7 | Strong password with lookaheads | 🔴 |
| 8 | camelCase to snake_case | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What's the difference between <code>re.match</code>, <code>re.search</code> and <code>re.fullmatch</code>?</b></summary>

`match` anchors at the start of the string, `search` scans for the first match
anywhere, and `fullmatch` requires the whole string to match. Use `fullmatch` for
validation.
</details>

<details>
<summary><b>Q2. What is the difference between greedy and lazy quantifiers?</b></summary>

Greedy quantifiers (`*`, `+`, `{m,n}`) match as much as possible, then backtrack.
Lazy ones (`*?`, `+?`, `{m,n}?`) match as little as possible and expand only if
needed. For example, `<.+>` vs `<.+?>` on `"<a><b>"`.
</details>

<details>
<summary><b>Q3. What is catastrophic backtracking and how do you prevent it?</b></summary>

With nested or overlapping quantifiers (e.g. `(a+)+`, `(.*)*`), a backtracking
engine tries exponentially many ways to split the input before failing. Prevent
it by removing ambiguity (no nested quantifiers on the same characters), using
specific character classes, atomic groups or possessive quantifiers (3.11+),
limiting input size, or using a linear-time engine like RE2 for untrusted input.
</details>

<details>
<summary><b>Q4. Why use raw strings for regex patterns?</b></summary>

Python processes backslash escapes in normal strings before `re` sees them. Raw
strings pass backslashes through untouched, so `r"\bword\b"` reaches the regex
engine as a word boundary instead of two backspace characters.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I always write patterns as raw strings
- [ ] I know when to use `search`, `match`, `fullmatch`, `findall` and `finditer`
- [ ] I can capture parts of a match with groups and named groups
- [ ] I can transform text with `re.sub` (including with a function)
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges and understand catastrophic backtracking

---

## 📚 Further reading

- [`re` - Regular expression operations](https://docs.python.org/3/library/re.html)
- [Regular Expression HOWTO](https://docs.python.org/3/howto/regex.html)
- [regex101.com - test and explain patterns (choose the Python flavour)](https://regex101.com/)
- [OWASP - Regular expression Denial of Service](https://owasp.org/www-community/attacks/Regular_expression_Denial_of_Service_-_ReDoS)

---

[⬅️ Day 24](../Day-24-Dates-and-Times/README.md) · [🏠 Course Home](../README.md) · [Day 26 ➡️](../Day-26-Collections-and-Itertools/README.md)
