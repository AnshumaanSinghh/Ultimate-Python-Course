# Day 03 - Operators

> **Phase 1 - Foundations** · ⏱️ ~60 min · Level: 🟢 Beginner

[⬅️ Day 02 - Variables & Data Types](../Day-02-Variables-and-Data-Types/README.md) · [🏠 Course Home](../README.md) · [Day 04 - Strings ➡️](../Day-04-Strings/README.md)

---

## 🎯 What you'll learn today

- **Arithmetic** operators, including the special ones: `/`, `//`, `%` and `**`
- **Comparison** operators that produce `True` / `False`
- **Logical** operators `and`, `or`, `not` and how they combine conditions
- **Assignment** shortcuts like `+=` and `*=`
- **Identity** (`is`) and **membership** (`in`) operators
- **Operator precedence**: which operation happens first

---

## 📖 Lesson

### 1. Arithmetic operators

| Operator | Name | Example | Result |
|----------|------|---------|--------|
| `+` | addition | `7 + 2` | `9` |
| `-` | subtraction | `7 - 2` | `5` |
| `*` | multiplication | `7 * 2` | `14` |
| `/` | division (always gives a float) | `7 / 2` | `3.5` |
| `//` | floor division (rounds **down**) | `7 // 2` | `3` |
| `%` | modulo (the **remainder**) | `7 % 2` | `1` |
| `**` | exponent (power) | `7 ** 2` | `49` |

```python
print(10 / 2)      # 5.0  <- "/" ALWAYS returns a float, even for whole results
print(10 // 3)     # 3    <- how many whole times 3 fits into 10
print(10 % 3)      # 1    <- what's left over
print(2 ** 10)     # 1024
```

`//` and `%` are best friends. They split a number into "whole groups" and
"leftovers":

```python
total_minutes = 135
hours = total_minutes // 60      # 2
minutes = total_minutes % 60     # 15
print(hours, "h", minutes, "min")   # 2 h 15 min
```

`%` is also the standard way to test whether a number is **even**: `n % 2 == 0`.

Mixing an `int` with a `float` always gives a `float`: `3 + 0.5` is `3.5`.

### 2. Comparison operators

Comparisons ask a question and answer with a `bool`:

| Operator | Meaning | Example | Result |
|----------|---------|---------|--------|
| `==` | equal to | `5 == 5` | `True` |
| `!=` | not equal to | `5 != 3` | `True` |
| `<` / `>` | less / greater than | `3 < 5` | `True` |
| `<=` / `>=` | less / greater than or equal | `5 >= 5` | `True` |

> ⚠️ `=` assigns a value, while `==` **compares** two values. Mixing them up is the
> #1 beginner bug.

Python lets you **chain** comparisons, just like in maths:

```python
age = 25
print(18 <= age < 65)    # True - same as (18 <= age) and (age < 65)
```

Strings compare **alphabetically** (by character code): `"apple" < "banana"` is
`True`, but `"Zebra" < "apple"` is also `True` because uppercase letters come first.

### 3. Logical operators

| Operator | Result is `True` when... |
|----------|---------------------------|
| `a and b` | **both** `a` and `b` are true |
| `a or b` | **at least one** of them is true |
| `not a` | `a` is false |

```python
has_ticket = True
is_vip = False
print(has_ticket and is_vip)   # False
print(has_ticket or is_vip)    # True
print(not is_vip)              # True
```

**Short-circuit evaluation:** Python stops as soon as it knows the answer.
In `False and anything`, the "anything" is never even evaluated. That lets you
write safe checks:

```python
count = 0
print(count != 0 and 10 / count > 1)   # False - the division never runs!
```

### 4. Assignment operators

Shortcuts for "update a variable using its own value":

| Shortcut | Same as |
|----------|---------|
| `x += 3` | `x = x + 3` |
| `x -= 3` | `x = x - 3` |
| `x *= 3` | `x = x * 3` |
| `x /= 3` | `x = x / 3` |
| `x //= 3` | `x = x // 3` |
| `x %= 3` | `x = x % 3` |
| `x **= 3` | `x = x ** 3` |

> Python has **no** `x++` or `x--`. Write `x += 1`.

### 5. Identity and membership

- `is` / `is not` check whether two names refer to the **same object**.
  Use them almost only with `None`: `if result is None:`.
- `in` / `not in` check whether something is **inside** a collection. For strings,
  it checks for a substring:

```python
email = "student@example.com"
print("@" in email)          # True
print("gmail" in email)      # False
print("spam" not in email)   # True
```

### 6. Operator precedence

When an expression has several operators, Python follows an order (highest first):

| Priority | Operators |
|:--------:|-----------|
| 1 | `( )` parentheses |
| 2 | `**` |
| 3 | `-x` (negation) |
| 4 | `*`, `/`, `//`, `%` |
| 5 | `+`, `-` |
| 6 | comparisons `==`, `!=`, `<`, `>`, `<=`, `>=`, `is`, `in` |
| 7 | `not` |
| 8 | `and` |
| 9 | `or` |

```python
print(2 + 3 * 4)      # 14, not 20
print((2 + 3) * 4)    # 20
print(-2 ** 2)        # -4 !  ** happens before the minus sign
```

**When in doubt, add parentheses.** They make your intent obvious to readers too.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `if x = 5:` | `SyntaxError` | Use `==` to compare |
| Expecting `7 / 2` to be `3` | You get `3.5` | Use `//` for whole-number division |
| `-7 // 2` expected `-3` | You get `-4` | `//` rounds **down** (toward negative infinity) |
| `0.1 + 0.2 == 0.3` | `False`! | Use `math.isclose(0.1 + 0.2, 0.3)` |
| `x++` | `SyntaxError` | `x += 1` |
| `if age > 18 and < 65:` | `SyntaxError` | `if 18 < age < 65:` |
| `if answer == "y" or "yes":` | Always `True` (`"yes"` is truthy) | `if answer == "y" or answer == "yes":` (or `in`, Day 9) |
| `x is 5` | `SyntaxWarning`, unreliable | Use `==` for values. `is` is for `None`. |
| `10 / 0` | `ZeroDivisionError` | Check the divisor first |

---

## 🧠 Pro Corner

**`and` / `or` return operands, not booleans.** `a or b` returns `a` if `a` is
truthy, otherwise `b`. `a and b` returns `a` if `a` is falsy, otherwise `b`. This gives
handy idioms (but use them only with care, because `0` and `""` are falsy too):

```python
display = nickname or "Guest"         # fallback value
ratio = attempts and hits / attempts  # 0 if attempts == 0, no ZeroDivisionError
```

**Floor division and modulo follow the divisor's sign.** Python guarantees
`(a // b) * b + (a % b) == a`, and `//` floors toward negative infinity. So
`-7 // 2 == -4` and `-7 % 2 == 1`. C and Java truncate toward zero instead (giving
`-3` and `-1`). Python's choice makes `%` perfect for "wrap-around" maths like clock
hours and array indices. `divmod(a, b)` returns both results in one call.

**Floats are compared with tolerance.** `math.isclose(a, b, rel_tol=1e-9, abs_tol=0.0)`.
Remember `abs_tol` when comparing to zero, since a relative tolerance is meaningless there.

**Bitwise operators** work on the binary digits of integers: `&` (AND), `|` (OR),
`^` (XOR), `~` (NOT), `<<` / `>>` (shift). `x & 1` tests oddness, `1 << n` is
`2 ** n`, and `flags & MASK` checks permission bits. They're also overloaded for
sets (Day 12) and dicts (`d1 | d2`, Python 3.9+).

**The walrus operator `:=`** (PEP 572, Python 3.8+) assigns *inside* an expression:
`if (n := len(text)) > 10: print(n)`. It's most useful in `while` loops and
comprehensions. Don't overuse it.

**Operators are method calls.** `a + b` becomes `type(a).__add__(a, b)` (falling back
to `type(b).__radd__`), and `a < b` calls `__lt__`. That's how `"ab" * 3` and
`[1] + [2]` work, and how you'll overload operators for your own classes on Day 35.
The `operator` module exposes them as functions (`operator.add`,
`operator.itemgetter`) for use with `sorted()`, `map()` and `functools.reduce`.

**Constant folding.** CPython's compiler pre-computes constant expressions, so
`x = 24 * 60 * 60` stores `86400` directly in the bytecode (`dis.dis` shows it).
Write the readable version and the speed is the same.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), write your code under each exercise, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Arithmetic workout | 🟢 |
| 2 | Seconds to h:m:s | 🟢 |
| 3 | Even or not? | 🟢 |
| 4 | Score updates with `+=` and friends | 🟢 |
| 5 | Chained comparisons | 🟡 |
| 6 | Leap years with `and` / `or` | 🟡 |
| 7 | Membership tests | 🟡 |
| 8 | Short-circuit tricks | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is the difference between <code>/</code> and <code>//</code>?</b></summary>

`/` is true division and always returns a `float` (`7 / 2 == 3.5`). `//` is floor
division. It rounds the result **down** to the nearest whole number and returns an
`int` for int operands (`7 // 2 == 3`, `-7 // 2 == -4`).
</details>

<details>
<summary><b>Q2. What does <code>0 or "" or None or "default"</code> evaluate to?</b></summary>

`"default"`. `or` returns the first truthy operand, or the last operand if all are
falsy. Here `0`, `""` and `None` are all falsy.
</details>

<details>
<summary><b>Q3. What is short-circuit evaluation and why does it matter?</b></summary>

`and` / `or` stop evaluating as soon as the result is known. `False and f()` never
calls `f()`. It's used for guards (`x is not None and x.value > 0`) and efficiency.
It also matters for side effects: a function on the right side might not run.
</details>

<details>
<summary><b>Q4. Why is <code>-2 ** 2</code> equal to <code>-4</code>?</b></summary>

`**` binds tighter than unary minus, so it's `-(2 ** 2)`. Write `(-2) ** 2` to get
`4`. (Also, `2 ** -1` is `0.5`: `**` binds less tightly than a unary operator on its right.)
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can explain `/` vs `//` and what `%` returns
- [ ] I can combine conditions with `and`, `or`, `not`
- [ ] I can use `+=` and the other assignment shortcuts
- [ ] I know when to use `in` and when to use `is`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I can explain what `a or b` actually returns

---

## 📚 Further reading

- [Numeric types and operations](https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex)
- [Boolean operations: `and`, `or`, `not`](https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not)
- [Operator precedence table](https://docs.python.org/3/reference/expressions.html#operator-precedence)
- [The `operator` module](https://docs.python.org/3/library/operator.html)
- [PEP 572 - Assignment expressions (walrus)](https://peps.python.org/pep-0572/)

---

[⬅️ Day 02](../Day-02-Variables-and-Data-Types/README.md) · [🏠 Course Home](../README.md) · [Day 04 ➡️](../Day-04-Strings/README.md)
