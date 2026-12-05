# Day 45 - Async Python

> **Phase 5 - Professional Python** · ⏱️ ~75 min · Level: 🔴 Advanced

[⬅️ Day 44 - Concurrency: Threads & Processes](../Day-44-Concurrency-Threads-and-Processes/README.md) · [🏠 Course Home](../README.md) · [Day 46 - HTTP & APIs ➡️](../Day-46-HTTP-and-APIs/README.md)

---

## 🎯 What you'll learn today

- What **asynchronous** programming is and when it helps
- How to write **coroutines** with `async def` and pause them with `await`
- How the **event loop** runs many coroutines on a single thread
- How to run things concurrently with `asyncio.gather()` and `asyncio.create_task()`
- How to add **timeouts**, and how to limit concurrency with a `Semaphore`
- Async generators, `async for` and async comprehensions
- How to call blocking code safely with `asyncio.to_thread()`

---

## 📖 Lesson

### 1. The idea: don't sit idle while waiting

Picture a waiter in a restaurant. A *synchronous* waiter takes an order, walks it
to the kitchen, **stands there until the food is ready**, serves it, and only then
goes to the next table. An *asynchronous* waiter hands the order to the kitchen and
**serves other tables while the food cooks**.

That's asyncio: **one thread** that switches to other work whenever the current task
would otherwise just wait (for a network reply, a database, a timer...).

| | Threads (Day 44) | asyncio (today) |
|---|------------------|-----------------|
| Who decides when to switch? | The OS, at *any* moment | **You**, only at `await` |
| How many at once? | Hundreds | Tens of thousands |
| Race conditions | Common (need locks) | Rare (switches only at `await`) |
| Good for | I/O with blocking libraries | I/O with async libraries (aiohttp, asyncpg...) |
| CPU-heavy work? | No (GIL) | No (it blocks the loop). Use processes. |

### 2. Coroutines: `async def` and `await`

```python
import asyncio

async def make_tea():             # "async def" creates a COROUTINE FUNCTION
    print("Boiling water...")
    await asyncio.sleep(1)        # pause HERE and let other tasks run
    print("Tea is ready!")
    return "tea"

result = asyncio.run(make_tea())  # start the event loop and run the coroutine
```

- Calling `make_tea()` does **not** run it. It returns a **coroutine object**.
- `await` runs a coroutine (or anything "awaitable") and waits for its result. While
  waiting, the event loop runs other tasks.
- `asyncio.run(...)` is the entry point. Call it **once**, at the top of your program.
- You can only use `await` **inside** an `async def` function.

> ⚠️ `time.sleep(1)` inside async code **freezes everything**, because it blocks the
> one and only thread. Always use `await asyncio.sleep(1)`.

### 3. Running coroutines concurrently with `gather`

Awaiting one coroutine after another is still sequential:

```python
await make_tea()      # 1 second
await make_toast()    # another second -> 2 s total
```

`asyncio.gather` runs them **at the same time** and returns all results, in order:

```python
tea, toast = await asyncio.gather(make_tea(), make_toast())   # ~1 s total
```

### 4. Tasks: start now, await later

`asyncio.create_task(coro)` schedules a coroutine to start running **right away**
in the background and gives you a `Task` object to await later:

```python
task = asyncio.create_task(make_tea())   # starts running at the next await
print("I can do other things meanwhile")
tea = await task                         # get the result when I need it
```

Python 3.11+ adds `asyncio.TaskGroup`, a safer way to run many tasks: if one
fails, the others are cancelled.

```python
async with asyncio.TaskGroup() as tg:     # 3.11+
    t1 = tg.create_task(make_tea())
    t2 = tg.create_task(make_toast())
# both are finished here
```

### 5. Timeouts

Never wait forever on something that might hang:

```python
try:
    result = await asyncio.wait_for(slow_operation(), timeout=2)
except asyncio.TimeoutError:
    print("Gave up after 2 seconds")
```

On Python 3.11+ you can also write `async with asyncio.timeout(2): ...`.

### 6. Limiting concurrency with a `Semaphore`

Launching 10,000 requests at once can overwhelm a server (or get you blocked).
A `Semaphore(5)` lets at most 5 tasks into a block at a time:

```python
limit = asyncio.Semaphore(5)

async def polite_fetch(url):
    async with limit:             # waits here if 5 are already inside
        return await fetch(url)
```

### 7. Async iteration

An **async generator** is an `async def` function that uses `yield`. Loop over it
with `async for`:

```python
async def ticker(n):
    for i in range(n):
        await asyncio.sleep(0.1)
        yield i

async def main():
    async for value in ticker(3):
        print(value)
    squares = [v * v async for v in ticker(3)]   # async comprehension
```

### 8. Calling blocking code from async code

Some libraries are not async (e.g. `requests`, or a slow calculation). Run them in a
thread so the event loop stays responsive:

```python
result = await asyncio.to_thread(blocking_function, arg)      # Python 3.9+
```

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Calling `fetch()` without `await` | You get a coroutine object, not a result, plus a *"coroutine was never awaited"* warning | `await fetch()` |
| Using `time.sleep()` in a coroutine | The whole program freezes. No other task can run. | `await asyncio.sleep()` |
| Calling `asyncio.run()` inside a running loop (e.g. Jupyter) | `RuntimeError: asyncio.run() cannot be called from a running event loop` | Use `await main()` directly there |
| Awaiting in a loop: `for u in urls: await fetch(u)` | Runs one at a time, so there's no speed-up | `await asyncio.gather(*(fetch(u) for u in urls))` |
| Creating a task and not keeping a reference | The task can be garbage-collected before it finishes | Keep tasks in a variable/set, or use `TaskGroup` |
| CPU-heavy work inside a coroutine | Blocks the loop just like `time.sleep` | `loop.run_in_executor(ProcessPoolExecutor(), ...)` |
| Using `asyncio.get_event_loop()` to start programs | Deprecated pattern; warnings in 3.12+ | Use `asyncio.run(main())` |

---

## 🧠 Pro Corner

**Coroutines are generators in disguise.** Under the hood, a coroutine is a
resumable function: `await` suspends it (like `yield`) and hands control back to
the event loop. The loop keeps a queue of ready callbacks and uses the OS's I/O
multiplexer (`select`, `epoll`, `kqueue`, or IOCP on Windows) to learn which sockets
are ready. Then it resumes the coroutines waiting on them. You can drive a coroutine
by hand with `coro.send(None)` to see this.

**Cooperative scheduling means fairness is your job.** A coroutine that never
awaits starves every other task. In a long CPU loop, `await asyncio.sleep(0)`
yields control voluntarily. Enable debug mode with `asyncio.run(main(), debug=True)`
or `PYTHONASYNCIODEBUG=1`. It logs callbacks slower than 100 ms and coroutines that
were never awaited.

**Cancellation is an exception.** `task.cancel()` raises `asyncio.CancelledError`
*inside* the task at its current `await`. Clean up in `finally`, and re-raise
`CancelledError` if you catch it. `wait_for` and `asyncio.timeout` work by cancelling.
Wrap a task in `asyncio.shield()` to protect it from an outer cancellation.

**`gather` vs `TaskGroup` vs `wait` vs `as_completed`:**

| API | Returns | On error |
|-----|---------|----------|
| `gather(*aws)` | list of results in order | first exception propagates, others keep running (unless `return_exceptions=True`) |
| `TaskGroup` (3.11+) | you hold the tasks | cancels siblings, raises an `ExceptionGroup` (`except*`) |
| `wait(tasks, return_when=...)` | `(done, pending)` sets | nothing raised; inspect each task |
| `as_completed(aws)` | iterator in completion order | raises when you await the failing one |

**Event loop policy and uvloop.** `uvloop` (a libuv-based loop) can make asyncio
servers 2-4x faster on Linux/macOS. Windows uses the `ProactorEventLoop` (IOCP) by
default since 3.8.

**Sync and async don't mix freely.** Async "colours" your code: only async
functions can `await`. Bridge the two worlds with `asyncio.to_thread` (sync → thread)
and `asyncio.run_coroutine_threadsafe(coro, loop)` (another thread → loop).

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each coroutine, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Your first coroutine | 🟢 |
| 2 | Run coroutines concurrently with `gather` | 🟢 |
| 3 | Start a background task | 🟢 |
| 4 | Give up after a timeout | 🟡 |
| 5 | An async generator | 🟡 |
| 6 | Polite crawler with a `Semaphore` | 🟡 |
| 7 | Retry with exponential backoff | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is the difference between concurrency with asyncio and with threads?</b></summary>

asyncio uses **cooperative** multitasking on one thread: tasks switch only at `await`
points, so shared state is safer and overhead per task is tiny (thousands of tasks are
fine). Threads use **pre-emptive** multitasking scheduled by the OS: switches can happen
anywhere, so you need locks, but blocking (non-async) libraries work as-is.
</details>

<details>
<summary><b>Q2. What happens if you call a coroutine function without awaiting it?</b></summary>

It returns a coroutine object and **nothing runs**. When the object is garbage
collected, Python emits `RuntimeWarning: coroutine '...' was never awaited`.
</details>

<details>
<summary><b>Q3. Does asyncio make CPU-bound code faster?</b></summary>

No. It runs on a single thread, so CPU-heavy code blocks the event loop and every
other task. Offload it to a process pool with `loop.run_in_executor(ProcessPoolExecutor(), fn, ...)`.
</details>

<details>
<summary><b>Q4. How do you cancel a task, and how should the task respond?</b></summary>

Call `task.cancel()`. The task receives `asyncio.CancelledError` at its current
`await`. It should release resources in `finally` (or `async with`) and let the
exception propagate. Swallowing `CancelledError` breaks timeouts and shutdown.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can write a coroutine with `async def` / `await` and run it with `asyncio.run`
- [ ] I can run coroutines concurrently with `gather` and `create_task`
- [ ] I can add a timeout and limit concurrency with a `Semaphore`
- [ ] I know why `time.sleep` must never be used in async code
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenge

---

## 📚 Further reading

- [`asyncio` - Asynchronous I/O](https://docs.python.org/3/library/asyncio.html)
- [Coroutines and tasks](https://docs.python.org/3/library/asyncio-task.html)
- [Developing with asyncio (debug mode, common pitfalls)](https://docs.python.org/3/library/asyncio-dev.html)
- [PEP 492 - Coroutines with async and await syntax](https://peps.python.org/pep-0492/)
- [PEP 525 - Asynchronous generators](https://peps.python.org/pep-0525/)

---

[⬅️ Day 44](../Day-44-Concurrency-Threads-and-Processes/README.md) · [🏠 Course Home](../README.md) · [Day 46 ➡️](../Day-46-HTTP-and-APIs/README.md)
