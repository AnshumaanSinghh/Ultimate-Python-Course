# Day 44 - Concurrency: Threads & Processes

> **Phase 5 - Professional Python** · ⏱️ ~75 min · Level: 🔴 Advanced

[⬅️ Day 43 - Clean Code & PEP 8](../Day-43-Clean-Code-and-PEP8/README.md) · [🏠 Course Home](../README.md) · [Day 45 - Async Python ➡️](../Day-45-Async-Python/README.md)

---

## 🎯 What you'll learn today

- The difference between **concurrency** and **parallelism**
- How to run code in **threads** with the `threading` module
- What a **race condition** is and how a `Lock` prevents it
- How threads talk safely through a `queue.Queue` (producer/consumer)
- How to use **processes** (`multiprocessing`) for CPU-heavy work
- The easy, modern way: `concurrent.futures` (`ThreadPoolExecutor`, `ProcessPoolExecutor`)
- What the **GIL** is, and how to choose: **I/O-bound → threads**, **CPU-bound → processes**

---

## 📖 Lesson

### 1. Concurrency vs parallelism

Imagine cooking dinner:

- **Concurrency** is *one* cook juggling several dishes: put the pasta on, chop
  salad while the water boils, stir the sauce. Tasks **overlap in time**, but only
  one thing happens at any instant.
- **Parallelism** is *several* cooks each working on a dish **at the same moment**.

Most programs spend a lot of time **waiting**: for a website to answer, for a file
to download, for a database to reply. That's **I/O-bound** work. Other programs keep the
CPU busy crunching numbers. That's **CPU-bound** work.

| Kind of work | Example | Best tool in Python |
|--------------|---------|---------------------|
| I/O-bound (waiting) | downloading 100 web pages, reading many files | **threads** or **asyncio** (Day 45) |
| CPU-bound (computing) | resizing images, crunching numbers, hashing | **processes** |

### 2. Threads with `threading`

A **thread** is an independent flow of execution inside your program. All
threads share the same memory (the same variables).

```python
import threading
import time

def download(name):
    time.sleep(1)                # pretend we're waiting for the network
    print(f"{name} done")

threads = [threading.Thread(target=download, args=(f"file{i}",)) for i in range(3)]
for t in threads:
    t.start()                    # begin running in the background
for t in threads:
    t.join()                     # wait until it finishes
```

Three one-second "downloads" finish in about **one** second, not three, because
the waiting overlaps.

> `start()` launches the thread. `join()` waits for it. Forgetting `join()` means your
> main program might carry on (or exit) before the work is finished.

### 3. Race conditions and locks

Because threads share memory, two of them can update the same variable at the
same time and **lose updates**:

```python
counter = 0

def add_many():
    global counter
    for _ in range(100_000):
        counter += 1          # read, add, write: NOT one atomic step!
```

`counter += 1` is really three steps: **read** the value, **add** 1, **write** it
back. If two threads read `5` at the same time, both write `6`, and one increment
is lost. That bug is a **race condition**.

A `Lock` lets only **one thread at a time** into a critical section:

```python
lock = threading.Lock()

def add_many_safely():
    global counter
    for _ in range(100_000):
        with lock:            # acquire... (released automatically at the end)
            counter += 1
```

### 4. Producer / consumer with `queue.Queue`

`queue.Queue` is a **thread-safe** container: it handles all the locking for
you. One thread **puts** work in, others **get** work out.

```python
import queue
q = queue.Queue()
q.put("job 1")         # producer side
job = q.get()          # consumer side (waits if the queue is empty)
q.task_done()          # tell the queue this job is finished
```

A common pattern is to send a special **sentinel** value (like `None`) to tell
consumers "no more work, please stop".

### 5. Processes with `multiprocessing`

A **process** is a whole separate Python interpreter with its **own memory**.
Processes really run in parallel on different CPU cores, so they're the tool for
CPU-bound work.

```python
from multiprocessing import Process

def crunch(n):
    print(sum(i * i for i in range(n)))

if __name__ == "__main__":       # REQUIRED on Windows and macOS!
    p = Process(target=crunch, args=(1_000_000,))
    p.start()
    p.join()
```

> ⚠️ On Windows and macOS, new processes **re-import your file**. Without the
> `if __name__ == "__main__":` guard, each child would start more children, forever.
> Worker functions must also be defined at the **top level** of the module so they can
> be sent ("pickled") to the child process.

### 6. The easy way: `concurrent.futures`

`concurrent.futures` gives threads and processes the **same simple interface**,
a *pool* of workers that you hand jobs to:

```python
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

with ThreadPoolExecutor(max_workers=5) as pool:
    results = list(pool.map(download, ["a", "b", "c"]))   # results in input order
```

Swap `ThreadPoolExecutor` for `ProcessPoolExecutor` and the same code uses
processes. `pool.submit(fn, arg)` returns a **Future**, a placeholder for a
result that isn't ready yet. Call `future.result()` to wait for it, or loop over
`as_completed(futures)` to handle results **as soon as each finishes**.

### 7. The GIL: why threads don't speed up number crunching

CPython has a **Global Interpreter Lock (GIL)**: only one thread can run Python
bytecode at a time. Threads still help with I/O, because a thread that is *waiting*
releases the GIL so another can run. But for pure-Python calculations, two threads
take about as long as one. Processes sidestep the GIL because each has its own
interpreter (and its own GIL).

| | Threads | Processes |
|---|---------|-----------|
| Memory | shared (easy, but needs locks) | separate (safe, but data must be copied/pickled) |
| Start-up cost | tiny | larger (a new interpreter) |
| Good for | I/O-bound work | CPU-bound work |
| Affected by the GIL? | yes | no |

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| No `if __name__ == "__main__":` guard with processes | `RuntimeError` about bootstrapping, or endless child processes on Windows/macOS | Put process-starting code under the guard |
| Defining a worker as a `lambda` or nested function for a process pool | `PicklingError: Can't pickle <lambda>` | Define worker functions at the top level of the module |
| Calling `t.run()` instead of `t.start()` | The code runs in the **main** thread, with no concurrency at all | Always call `start()` |
| Forgetting `join()` | Main program exits or reads results before threads finish | `join()` each thread, or use an executor's `with` block |
| Updating shared data from threads without a lock | Lost updates, wrong totals, bugs that appear only sometimes | Use a `Lock`, a `Queue`, or avoid shared state |
| Using threads to speed up CPU-heavy pure-Python code | No speed-up (sometimes slower) because of the GIL | Use `ProcessPoolExecutor` |
| Ignoring exceptions inside futures | Errors silently disappear | Call `future.result()`: it re-raises the worker's exception |

---

## 🧠 Pro Corner

**What the GIL really protects.** The GIL makes CPython's reference counting and
internal data structures safe without fine-grained locks everywhere. A thread
holding the GIL is asked to release it every *switch interval*
(`sys.getswitchinterval()`, default 5 ms), and it releases it during blocking I/O
and in many C extensions (NumPy, hashlib on large inputs, zlib). That's why threads
*do* scale for I/O and for some C-heavy libraries.

**`+=` is not atomic.** Disassemble it and you'll see separate load, add and store
instructions (`dis.dis("x += 1")`). A thread switch can happen between any two of them.
Some operations *are* atomic by implementation (`list.append`, `dict[key] = value`),
but relying on that is fragile. Prefer explicit locks or queues.

**Free-threaded Python (PEP 703).** Python 3.13 ships an *experimental* build
without the GIL (`python3.13t`). Check it at runtime with
`sys._is_gil_enabled()` (3.13+). In that build, CPU-bound threads can run in
parallel, but your code must be genuinely thread-safe. Locks matter more, not less.

**Start methods.** `multiprocessing` can create children by `fork` (Linux default
up to 3.13, fast but unsafe with threads), `spawn` (Windows/macOS default: a fresh
interpreter that re-imports your module) or `forkserver` (Linux default from 3.14).
Choose explicitly with `multiprocessing.get_context("spawn")` for portable behaviour.

**Choosing pool sizes.** `ThreadPoolExecutor` defaults to `min(32, os.cpu_count() + 4)`.
For CPU-bound process pools, `os.cpu_count()` is a good start. Starting a pool
costs time, so reuse one pool for many small jobs. For tiny tasks, pass `chunksize`
to `ProcessPoolExecutor.map` to cut the pickling overhead.

**Other primitives worth knowing:** `RLock` (re-entrant), `Semaphore` (limit
concurrency to N), `Event` (one-shot signal), `Condition`, `Barrier`,
`threading.local()` (per-thread data), `multiprocessing.Manager` and
`shared_memory` for sharing data between processes.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Run a function in a thread | 🟢 |
| 2 | Start and join many threads | 🟢 |
| 3 | Fix the race condition with a lock | 🟢 |
| 4 | Thread pool `map` | 🟢 |
| 5 | Producer / consumer queue | 🟡 |
| 6 | First result wins with `as_completed` | 🟡 |
| 7 | Parallel prime counting with processes | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is the GIL, and does it mean Python can't do parallelism?</b></summary>

The Global Interpreter Lock lets only one thread execute Python bytecode at a time
in CPython. Threads still give real concurrency for I/O-bound work, because the GIL is
released while waiting. True CPU parallelism is available through
`multiprocessing` / `ProcessPoolExecutor`, through C extensions that release the GIL,
or through the experimental free-threaded build in 3.13+.
</details>

<details>
<summary><b>Q2. When would you choose threads over processes?</b></summary>

Threads for I/O-bound tasks (network, disk, waiting on subprocesses): they're cheap
and share memory. Processes for CPU-bound pure-Python work: they bypass the GIL but
cost more to start, and they must pickle arguments and results.
</details>

<details>
<summary><b>Q3. What is a race condition? How do you prevent one?</b></summary>

A bug where the result depends on the unpredictable timing of threads, e.g. two
threads doing `counter += 1` and losing an update. Prevent it with mutual exclusion
(`Lock`), thread-safe structures (`queue.Queue`), immutable data, or by not sharing
state (give each worker its own data and combine results at the end).
</details>

<details>
<summary><b>Q4. Why does multiprocessing need <code>if __name__ == "__main__":</code>?</b></summary>

With the `spawn` start method (default on Windows and macOS), each child process
imports the main module. Without the guard, the import would run the process-creation
code again, recursively creating children.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can explain I/O-bound vs CPU-bound work
- [ ] I can start, join and lock threads
- [ ] I can use `ThreadPoolExecutor` and `ProcessPoolExecutor`
- [ ] I know why the `__main__` guard is needed for processes
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenge and explained the GIL to someone

---

## 📚 Further reading

- [`threading` - thread-based parallelism](https://docs.python.org/3/library/threading.html)
- [`multiprocessing` - process-based parallelism](https://docs.python.org/3/library/multiprocessing.html)
- [`concurrent.futures`](https://docs.python.org/3/library/concurrent.futures.html)
- [`queue` - a synchronized queue class](https://docs.python.org/3/library/queue.html)
- [PEP 703 - Making the GIL optional](https://peps.python.org/pep-0703/)
- [Python HOWTO: free-threading](https://docs.python.org/3/howto/free-threading-python.html)

---

[⬅️ Day 43](../Day-43-Clean-Code-and-PEP8/README.md) · [🏠 Course Home](../README.md) · [Day 45 ➡️](../Day-45-Async-Python/README.md)
