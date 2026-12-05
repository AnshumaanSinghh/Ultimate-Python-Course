# Day 07 - While Loops

> **Phase 1 - Foundations** · ⏱️ ~60 min · Level: 🟢 Beginner

[⬅️ Day 06 - Conditionals](../Day-06-Conditionals/README.md) · [🏠 Course Home](../README.md) · [Day 08 - For Loops & Range ➡️](../Day-08-For-Loops-and-Range/README.md)

---

## 🎯 What you'll learn today

- How to repeat code with a `while` loop
- The **counter** and **accumulator** patterns
- How to avoid (and escape from) **infinite loops**
- How to leave a loop early with `break` and skip ahead with `continue`
- The little-known loop `else` clause
- How to keep asking until the user gives a valid answer

---

## 📖 Lesson

### 1. Why loops?

Printing 1 to 5 without a loop means writing `print()` five times. Printing 1 to
1000 that way is impossible to maintain. A **loop** repeats a block of code for you.

### 2. The `while` loop

A `while` loop repeats its block **as long as its condition is true**:

```python
count = 1                 # 1. start
while count <= 5:         # 2. condition checked BEFORE every repetition
    print(count)
    count += 1            # 3. change something, so the condition eventually becomes False
print("Done!")
```

```
1
2
3
4
5
Done!
```

Each repetition is called an **iteration**. When the condition becomes `False`,
Python jumps to the first line after the loop.

### 3. The counter and accumulator patterns

A **counter** tracks how many times something happened. An **accumulator** builds
up a result, such as a running total:

```python
n = 100
total = 0                 # accumulator starts "empty"
number = 1                # counter
while number <= n:
    total += number       # add this number to the running total
    number += 1
print(total)              # 5050
```

Accumulators work with strings too: `text += "more"`.

### 4. Infinite loops

If the condition never becomes `False`, the loop runs forever:

```python
count = 1
while count <= 5:
    print(count)          # forgot count += 1 -> prints 1 forever!
```

Press **Ctrl + C** in the terminal to stop a runaway program. Before running a
loop, always ask: *what makes the condition eventually false?*

### 5. `break`: leave the loop now

`break` exits the loop immediately, even if the condition is still true. It's
often used with `while True:` ("loop forever until I say stop"):

```python
number = 1
while True:
    if number * number > 50:
        break             # jump straight out of the loop
    number += 1
print(number)             # 8, the first number whose square is over 50
```

### 6. `continue`: skip to the next iteration

`continue` skips the rest of the current iteration and goes back to the condition:

```python
number = 0
while number < 10:
    number += 1
    if number % 3 == 0:
        continue          # skip multiples of 3
    print(number, end=" ")
# 1 2 4 5 7 8 10
```

> ⚠️ With `continue` in a `while` loop, make sure the counter is updated **before**
> the `continue`. Otherwise you get an infinite loop.

### 7. The loop `else` clause

A loop can have an `else` block. It runs **only if the loop finished without
hitting `break`**. It's perfect for "search, and report if nothing was found":

```python
n = 29
divisor = 2
while divisor < n:
    if n % divisor == 0:
        print(f"{n} is divisible by {divisor}")
        break
    divisor += 1
else:
    print(f"{n} is prime")   # runs because the loop never hit break
```

### 8. Input validation loops

`while` is ideal for "keep asking until the answer is valid":

```python
age_text = input("Enter your age: ")
while not age_text.isdigit():
    print("Please enter a whole number.")
    age_text = input("Enter your age: ")
age = int(age_text)
```

The lesson file shows this behind the `INTERACTIVE` flag, along with a number
guessing game.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Forgetting to update the counter | Infinite loop | Change the condition variable inside the loop. Press Ctrl+C to escape. |
| `while count < 5` when you meant to include 5 | Runs one time too few ("off-by-one") | Use `<=`, or trace the first and last iterations on paper |
| `continue` before the counter update | Infinite loop | Update the counter first, then `continue` |
| Resetting the accumulator inside the loop | Total is wrong (only the last value) | Initialise `total = 0` **before** the loop |
| Expecting `else` to run when the condition is false at some point | It also runs if the loop never started | `else` means "no `break` happened" |
| Using `while` to count a known number of times | Works, but it's wordy and error-prone | Tomorrow's `for` loop with `range()` is cleaner |

---

## 🧠 Pro Corner

**`while` vs `for`.** Use `for` (Day 8) when you know *what* you're iterating
over (a range, a string, a list). Use `while` when you loop *until something
happens*: user input, convergence, a game loop, polling, reading until end-of-data.
In CPython, `for i in range(n)` is noticeably faster than a hand-written `while`
counter, because the iteration and increment run in C instead of as separate
bytecode instructions (see `timeit` in the lesson).

**The walrus operator shines in `while` loops** (Python 3.8+). It assigns and tests
in one step, which avoids duplicating the "read" line:

```python
while (line := file.readline()):
    process(line)

while (command := input("> ")) != "quit":
    handle(command)
```

**Loop `else` is about `break`, not the condition.** Think of it as "nobreak".
Many style guides avoid it because it surprises readers, so add a `# no break`
comment when you use it. The alternative is a flag variable (`found = False`).

**Always bound loops that depend on external state.** A loop that retries a
network call or waits for a file should have a maximum number of attempts or a
timeout, and usually a back-off delay:

```python
attempt = 0
while not done and attempt < MAX_ATTEMPTS:
    attempt += 1
    ...
```

**Algorithms that are naturally `while` loops:** binary search (halve the range
until found), Euclid's GCD (`while b: a, b = b, a % b`), Newton's method (repeat
until the change is tiny), and the Collatz sequence. All of them are in the lesson
or the exercises.

**`itertools.count()`** gives an infinite counter for `for` loops
(`for i in count(1):`), which is often cleaner than `while True` plus a manual
counter.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), write your code under each exercise, and run:

```bash
python exercises.py
```

> If the program seems frozen, you've probably created an infinite loop. Press
> **Ctrl + C** and check that your loop's condition can become `False`.

| # | Exercise | Level |
|---|----------|-------|
| 1 | Countdown | 🟢 |
| 2 | Sum from 1 to n | 🟢 |
| 3 | Factorial | 🟢 |
| 4 | Count the digits | 🟢 |
| 5 | First power of two above a limit | 🟡 |
| 6 | Sum of digits | 🟡 |
| 7 | Skip multiples with `continue` | 🟡 |
| 8 | Prime check with `while`...`else` | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. When does a loop's <code>else</code> block run?</b></summary>

When the loop ends **without** a `break`. That includes the case where the loop
body never ran at all. It's useful for search loops: `break` when found, and
`else` handles "not found".
</details>

<details>
<summary><b>Q2. What is the difference between <code>break</code> and <code>continue</code>?</b></summary>

`break` exits the innermost loop entirely. `continue` skips the rest of the
current iteration and jumps back to the loop's condition (or next item, in a
`for` loop).
</details>

<details>
<summary><b>Q3. Write Euclid's algorithm for the greatest common divisor.</b></summary>

```python
while b:
    a, b = b, a % b
# a is now the GCD
```

Each step replaces `(a, b)` with `(b, a % b)` until the remainder is 0.
In practice, use `math.gcd(a, b)`.
</details>

<details>
<summary><b>Q4. Why is <code>for i in range(n)</code> usually faster than an equivalent <code>while</code> loop in CPython?</b></summary>

The `range` iterator produces the next integer and checks the end condition in C.
A `while` loop executes separate bytecode instructions for the comparison, the
addition and the jump on every iteration.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can write a `while` loop with a counter that stops correctly
- [ ] I can use the accumulator pattern for sums and strings
- [ ] I know how to stop an infinite loop (Ctrl + C)
- [ ] I can use `break`, `continue` and loop `else`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I can use the walrus operator in a `while` condition

---

## 📚 Further reading

- [`while` statements (reference)](https://docs.python.org/3/reference/compound_stmts.html#the-while-statement)
- [`break`, `continue` and `else` on loops (tutorial)](https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements-and-else-clauses-on-loops)
- [`itertools.count`](https://docs.python.org/3/library/itertools.html#itertools.count)
- [PEP 572 - Assignment expressions](https://peps.python.org/pep-0572/)

---

[⬅️ Day 06](../Day-06-Conditionals/README.md) · [🏠 Course Home](../README.md) · [Day 08 ➡️](../Day-08-For-Loops-and-Range/README.md)
