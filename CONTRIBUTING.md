# Contributing & Course Style Guide

Thanks for helping make this course better! Every day of the course follows the
same structure so learners always know where to look. Please read this guide
before adding or changing a lesson.

---

## 1. Ground rules

| Rule | Why |
|------|-----|
| **Python 3.10+ only.** Do not use syntax that needs 3.12+ (e.g. the `type X = ...` statement, PEP 695 generics `def f[T]()`, nested same-quote f-strings). | Learners may have an older Python. CI tests 3.10 → 3.13. |
| **Standard library only.** No `pip install` needed to run any file. Third-party tools (pytest, ruff, requests…) may be *mentioned* and shown in Markdown, but `.py` files must run without them (guard optional imports with `try/except ImportError`). | Zero setup friction for beginners. |
| **Every file must run cleanly** with `python file.py`, with **no keyboard input**, **no internet**, in under ~30 seconds. | The verifier (`scripts/verify_course.py`) and CI run every file automatically. |
| **Printed output is plain ASCII.** Use `->` not `→`, `[x]` not `✓`, no emoji inside `print()`. Emoji are fine in comments and Markdown. | Windows terminals/pipes using cp1252 crash on many Unicode symbols. |
| **Always pass `encoding="utf-8"`** to `open()`, `Path.read_text()`, `Path.write_text()`. | Avoids Windows-only bugs. |
| **Leave no files behind.** If a lesson writes files, use `tempfile` or delete them at the end. | The verifier fails if a run creates files in the repo. |
| **No `input()` that blocks.** Interactive demos sit behind a flag: `INTERACTIVE = False  # set to True to type your own answers`. Project apps run a scripted demo with `--demo`. | Automated runs have no keyboard. |
| **No AI/tool attribution lines** in files. | Keep the course clean. |

---

## 2. Folder layout of a normal day

```
Day-07-While-Loops/
├── README.md       # The lesson notes (start here)
├── lesson.py       # Runnable, heavily commented walkthrough of every concept
├── exercises.py    # Practice problems with a built-in self-check
└── solutions.py    # Fully worked, commented solutions (+ "pro" alternatives)
```

Some days need extra files (e.g. Day 19 ships a small package, Day 41 ships
`test_*.py` files). Extra files are fine; keep the four core files.

### Project days (20, 30, 38, 50)

```
Day-20-Project-Contact-Book/
├── README.md       # Project brief, requirements, step-by-step build plan, stretch goals
├── starter.py      # Skeleton with TODOs - learners build the app here
└── solution.py     # Complete, commented reference implementation
```

- `python solution.py` runs the real interactive app.
- `python solution.py --demo` runs a **scripted, non-interactive demo** (the verifier uses this).
- `python starter.py --demo` must also run without crashing (it can print "TODO: ..." messages).
- The capstone (Day 50) may be a package with `main.py`, modules and a `tests/` folder
  (with `tests/__init__.py`). `python main.py --demo` must work.

---

## 3. `README.md` template (per day)

Use these sections, in this order, with these emoji headings so every day looks
the same:

```markdown
# Day 07 - While Loops

> **Phase 1 - Foundations** · ⏱️ ~45 min · Level: 🟢 Beginner

[⬅️ Day 06 - Conditionals](../Day-06-Conditionals/README.md) · [🏠 Course Home](../README.md) · [Day 08 - For Loops & Range ➡️](../Day-08-For-Loops-and-Range/README.md)

---

## 🎯 What you'll learn today
- bullet list of 4-7 outcomes

## 📖 Lesson
### 1. First concept
Plain-English explanation, an analogy if it helps, then a short code block
**and its output**.

### 2. Second concept
...

## ⚠️ Common mistakes
| Mistake | What happens | Fix |
|---------|--------------|-----|

## 🧠 Pro Corner
Deeper material for experienced developers: how it works under the hood
(CPython internals, bytecode, memory), performance, idiomatic/"Pythonic"
patterns, edge cases, relevant PEPs, real-world usage.

## 🏋️ Practice
Short intro + table of exercises (number, title, level 🟢/🟡/🔴).
How to run: `python exercises.py`. Stuck? Peek at `solutions.py`.

## 💼 Interview questions
<details>
<summary><b>Q1. Question?</b></summary>

Answer.
</details>

## ✅ Checklist
- [ ] I ran `lesson.py` and read every comment
- [ ] I can explain ... in my own words
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenge

## 📚 Further reading
- Links to the official docs / PEPs (prefer docs.python.org)

---

[⬅️ Day 06](../Day-06-Conditionals/README.md) · [🏠 Course Home](../README.md) · [Day 08 ➡️](../Day-08-For-Loops-and-Range/README.md)
```

- Day 01 has no "previous" link; Day 50 has no "next" link.
- All relative links must point to folders that exist (the verifier checks).

---

## 4. `lesson.py` template

```python
"""
Day 07 - While Loops
====================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Change values, re-run, break things on purpose. That's how you learn!

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid
"""

# =============================================================================
# 1. THE BASIC WHILE LOOP
# =============================================================================
print("=" * 60)
print("1. The basic while loop")
print("=" * 60)

...
```

Guidelines:

- Numbered sections that match the README lesson sections.
- **Every non-trivial line gets a comment** written for a beginner.
- Sprinkle `# PRO TIP:` and `# GOTCHA:` comments throughout.
- Show results with `print()` so running the file *teaches* through its output.
  Print the expected value in a comment when helpful: `print(7 // 2)  # 3`.
- End with a **"PRO CORNER"** section that demonstrates something advanced
  (e.g. `dis` bytecode, `timeit` comparisons, `sys.getsizeof`, edge cases),
  followed by a short **recap** printed as a summary.
- Only use concepts taught *on or before* this day in the beginner sections.
  The PRO CORNER may use anything, but should say so
  (`# (This uses functions from Day 14 - come back later if it's new!)`).
- Aim for roughly 200-400 lines.

---

## 5. `exercises.py` and `solutions.py`

Each day has **6-8 exercises**:

- 3-4 × 🟢 **Beginner** - direct practice of today's ideas
- 2-3 × 🟡 **Intermediate** - combine ideas, small problems
- 1-2 × 🔴 **Pro challenge** - edge cases, efficiency, idiomatic code

Both files share the **same self-check** at the bottom, so `exercises.py`
reports progress and `solutions.py` proves the answers.

### Days 01-13 (before functions are taught): script style

Learners write top-level code that stores answers in **named variables**.
The checks read those variables with `globals()`.

```python
# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Your favourite number
# Create a variable called `favourite_number` that holds an integer.
# -----------------------------------------------------------------------------
# Write your code below this line 👇

```

### Days 14-50: function style

Learners fill in function stubs. A stub contains a docstring that states the
task with examples, and a body of `pass  # TODO: write your code here`.

```python
# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Greeting
# -----------------------------------------------------------------------------
def greet(name):
    """Return a greeting like 'Hello, Ana!' for the given name.

    >>> greet("Ana")
    'Hello, Ana!'
    """
    pass  # TODO: write your code here
```

### The self-check block (copy exactly, then add one test per exercise)

```python
# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
# =============================================================================
def _check(label, test):
    """Run one test function and print PASS/FAIL without crashing."""
    try:
        test()
    except AssertionError as error:
        print(f"  [FAIL] {label} -> {error}")
        return False
    except Exception as error:  # a bug in the exercise code
        print(f"  [FAIL] {label} -> {type(error).__name__}: {error}")
        return False
    print(f"  [PASS] {label}")
    return True


def _test_ex1():
    assert greet("Ana") == "Hello, Ana!", "greet('Ana') should return 'Hello, Ana!'"


if __name__ == "__main__":
    print("Day 14 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Greeting", _test_ex1),
        # ...
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
```

- Assertion messages must tell the learner **what was expected**.
- `exercises.py` must run without crashing even when nothing is solved
  (unsolved items simply show `[FAIL]`).
- `solutions.py` must pass **every** check. Its comments explain *why* each
  solution works, and many exercises add a `# PRO VERSION:` alternative.
  Its closing messages read `All solutions pass.` /
  `Some solutions failed - this file needs fixing!`.

---

## 6. Verify before you open a pull request

```bash
python scripts/verify_course.py          # everything
python scripts/verify_course.py 7        # just Day 07
python scripts/verify_course.py 20-25    # a range of days
```

The verifier runs every lesson, exercise, solution, project demo and test
suite, checks that solutions pass all their checks, that nothing is left
behind on disk, and that every relative Markdown link works.

## 7. Pull requests

1. Fork the repo and create a branch: `git checkout -b fix/day-07-typo`
2. Make your change and run the verifier.
3. Open a PR describing *what* changed and *why*.

Typos, clearer explanations, better exercises and translations are all welcome!
