# Day 50 - 🏆 Capstone: Task Manager

> **Phase 6 - Applied Python & Capstone** · ⏱️ 1-3 days to build yourself (30 min to explore) · Level: 🟡 → 🔴

[⬅️ Day 49 - Performance & Profiling](../Day-49-Performance-and-Profiling/README.md) · [🏠 Course Home](../README.md)

---

You made it to Day 50! 🎉 Today you put **everything** together into one real,
professional-quality program: a command-line **task manager** with a database,
validation, friendly errors, logging and a full test suite. Standard library only.

Use this project in one of two ways:

- 🟢 **Explore it:** run the demo, read the code file by file (every line is
  commented) and see how the ideas from 49 days fit together.
- 🔴 **Build it:** follow the **milestone plan** further down this page and
  write your own version from scratch, using this one only as a reference.

---

## 🎯 What you'll practise

- Structuring a real application as a **package** of focused modules
- Modelling data with **dataclasses** and **enums**, with validation built in
- Persisting data in **SQLite** safely (parameterised queries, transactions, schema versions)
- Separating **business logic** from **storage** and **user interface**
- Building a multi-command **CLI** with `argparse`
- Designing **custom exceptions** and meaningful **exit codes**
- **Testing** every layer with `unittest`, including date logic with a fake clock

---

## 🚀 Quick start

```bash
cd Day-50-Capstone-Task-Manager

python main.py --demo          # a guided tour using a throwaway database
python main.py --help          # every command and option
python -m unittest -v          # run the 113 tests
```

Then use it for real:

```bash
python main.py add Finish the Python course -p high -d friday -t learning
python main.py list
python main.py done 1
python main.py stats
```

Your tasks are saved in **`~/.task_manager/tasks.db`** (your home folder, not this repo).
To use another file, pass `--db PATH` or set the `TASK_MANAGER_DB` environment variable.
`--db :memory:` gives you a database that disappears when the command ends.

> 💡 You can also run the package directly: `python -m task_manager list`.

---

## ✨ Features

| Command | What it does | Example |
|---------|--------------|---------|
| `add` | Add a task with optional priority, due date and tags | `add Pay rent -p high -d 2026-12-31 -t home,bills` |
| `list` / `ls` | Open tasks, most urgent first. Filter and sort them. | `list --all --tag work --sort due` |
| `show` | Every detail of one task | `show 3` |
| `done` | Complete one or more tasks | `done 3 4 5` |
| `undo` | Reopen completed tasks | `undo 4` |
| `edit` | Change only the fields you pass | `edit 2 --due +7 --no-tags` |
| `delete` / `rm` | Delete tasks | `rm 6` |
| `search` | Case-insensitive search in titles and tags | `search report` |
| `stats` | Totals, a progress bar, overdue count | `stats` |
| `clear` | Delete all completed tasks | `clear` |

**Friendly due dates:** `2026-12-24`, `today`, `tomorrow`, `+3` (in three days),
or a weekday such as `friday` / `fri` (the next one).

**List options:** `--all`, `--done`, `--priority high`, `--tag work`, `--overdue`,
`--due-within 7`, `--sort smart|due|priority|created|title`.

### Example session

This is real output from `python main.py --demo`. The demo pretends it is
Wednesday 2026-12-02 so the output is identical on every run.

```text
$ python main.py add 'Write project report' --priority high --due today --tag work
Added task #1: Write project report

$ python main.py add 'Pay electricity bill' -p high -d 2026-11-30 -t home,bills
Added task #2: Pay electricity bill

$ python main.py list
ID  Done  Priority  Due                   Title                         Tags
--  ----  --------  --------------------  ----------------------------  ----------------
 2  [ ]   high      2026-11-30 (2d late)  Pay electricity bill          home,bills
 1  [ ]   high      2026-12-02 (today)    Write project report          work
 3  [ ]   medium    2026-12-05 (in 3d)    Read Fluent Python chapter 3  reading,learning
 5  [ ]   low       2026-12-05 (in 3d)    Plan weekend trip             personal
 4  [ ]   low       -                     Water the plants              home

5 tasks shown

$ python main.py stats
Tasks:      5 total, 4 open, 1 done
Progress:   [####................]  20%
Attention:  0 overdue, 1 due today
Open by priority: high 1 | medium 2 | low 1

$ python main.py show 99
error: Task #99 not found
(exit code 3)
```

### Exit codes

Scripts can react to *why* a command failed:

| Code | Meaning | Raised as |
|:----:|---------|-----------|
| 0 | Success | - |
| 1 | Unexpected application error | `TaskManagerError` |
| 2 | Invalid input (bad date, empty title, wrong option) | `ValidationError` / argparse |
| 3 | Task not found | `TaskNotFoundError` |
| 4 | Database problem | `StorageError` |
| 130 | Interrupted with Ctrl+C | `KeyboardInterrupt` |

---

## 🏗️ Architecture

```
            you type:  python main.py done 3
                              |
   +--------------------------v---------------------------+
   |  main.py / task_manager/__main__.py   (entry points) |
   +--------------------------+---------------------------+
                              |
   +--------------------------v---------------------------+
   |  cli.py      argparse -> handler -> exit code        |   USER INTERFACE
   |  formatting.py   Task objects -> text tables         |   (the only code that prints)
   +--------------------------+---------------------------+
                              |  plain Python values in, Task objects out
   +--------------------------v---------------------------+
   |  service.py  rules: add, complete, edit, sort, stats |   BUSINESS LOGIC
   |              (gets the current time from a "clock")  |   (no printing, no SQL)
   +--------------------------+---------------------------+
                              |  Task objects
   +--------------------------v---------------------------+
   |  storage.py  TaskRepository: the only code with SQL  |   PERSISTENCE
   +--------------------------+---------------------------+
                              |
                        SQLite file (~/.task_manager/tasks.db)

   models.py (Task, Priority, Status, validation) and exceptions.py
   are shared by every layer.
```

**The golden rule:** each layer only talks to the layer directly below it.
`cli.py` never writes SQL, and `storage.py` never prints. That's why the same
`TaskService` could power a web app or a GUI tomorrow without changes.

### File by file

| File | Responsibility | Course days used |
|------|----------------|------------------|
| [`main.py`](main.py) | Entry point and the scripted `--demo` | 19 (`__main__`), 21 (`tempfile`), 48 |
| [`task_manager/__init__.py`](task_manager/__init__.py) | Package version and public API | 19 |
| [`task_manager/__main__.py`](task_manager/__main__.py) | Makes `python -m task_manager` work | 19 |
| [`task_manager/exceptions.py`](task_manager/exceptions.py) | Error hierarchy with exit codes | 22, 33 |
| [`task_manager/models.py`](task_manager/models.py) | `Task`, `Priority`, `Status`, validation, friendly dates | 6, 24, 25, 37, 39 |
| [`task_manager/storage.py`](task_manager/storage.py) | SQLite repository, transactions, schema versioning | 21, 29, 42, 47 |
| [`task_manager/service.py`](task_manager/service.py) | Business rules, sorting, statistics | 14-17, 26, 31, 37 |
| [`task_manager/formatting.py`](task_manager/formatting.py) | Tables, progress bar, details view | 5, 8, 13 |
| [`task_manager/cli.py`](task_manager/cli.py) | argparse subcommands, logging setup, exit codes | 16, 22, 42, 48 |
| [`tests/`](tests/) | 113 unittest tests covering every layer | 41 |

### Design decisions (read these, pros 🔴)

1. **Immutable `Task` (`@dataclass(frozen=True)`).** Changes create a new
   object with `dataclasses.replace()`, which re-runs validation in `__post_init__`.
   No other code can modify a task behind your back.
2. **Validation at the boundary of the model.** A `Task` cannot exist with an
   empty title or a malformed tag, so no other layer re-checks. The database adds
   `CHECK` constraints as a second line of defence.
3. **Repository pattern.** All SQL lives in `storage.py`. Tests use `":memory:"`
   databases that are fast and isolated.
4. **Injected clock.** `TaskService(repo, clock=...)` never calls
   `datetime.now()` directly, so "overdue" logic is tested with fixed dates and
   the demo output is deterministic.
5. **A sentinel for "not given".** `edit_task(due=UNSET)` leaves the due date
   alone, while `due=None` removes it. A one-member `Enum` is a sentinel that type
   checkers understand.
6. **Handlers return exit codes; only the entry point calls `sys.exit()`.**
   `cli.main()` is therefore an ordinary function that tests call directly with
   `io.StringIO` streams.
7. **Logging is configured once, in the app.** Library modules only call
   `logging.getLogger(__name__)`. `-v` turns on DEBUG output on stderr.
8. **Schema versioning with `PRAGMA user_version`.** Upgrading the table layout
   later means adding an `if version < 2:` step in `_migrate()`.
9. **Data outside the repo.** The default database lives in the home folder, so
   deleting or updating the code never deletes your tasks.

---

## 🛠️ Build it yourself: milestone plan

Create a fresh folder (e.g. `my_task_manager/`) and build the app step by step.
After every milestone, **run it and test it** before moving on. Peek at this
project's files only when you're stuck.

### Milestone 1 - The model (Days 22, 37)
- Create `exceptions.py` with `TaskManagerError` and a `ValidationError` subclass.
- Create `models.py` with `Priority` (LOW/MEDIUM/HIGH) and `Status` (TODO/DONE) enums.
- Write a `Task` dataclass: `title`, `priority`, `due`, `tags`, `status`, `id`, `created_at`.
- In `__post_init__`, reject empty titles and clean up whitespace.
- ✅ **Check:** `Task("  hi  ").title == "hi"` and `Task("")` raises `ValidationError`.

### Milestone 2 - Friendly input (Days 24, 25)
- `Priority.parse("h")` accepts `low/medium/high`, `l/m/h` and `1/2/3`.
- `clean_tags(["Work", "home,work"])` returns `("work", "home")`.
- `parse_due(text, today)` understands ISO dates, `today`, `tomorrow` and `+N`.
- ✅ **Check:** write 5 `unittest` tests for `parse_due` with a fixed `today`.

### Milestone 3 - Storage (Days 29, 47)
- `TaskRepository(path)` connects to SQLite and creates the `tasks` table.
- Implement `add`, `get`, `find` (all tasks), `update` and `delete` using `?` placeholders only.
- Make the repository a context manager that **closes** the connection.
- ✅ **Check:** add a task, close the repository, reopen the file, and `get` the task back.

### Milestone 4 - The service (Days 14-17)
- `TaskService(repository, clock=datetime.now)` with `add_task`, `list_tasks`,
  `complete_task`, `delete_task`.
- Sort open tasks with a key function: overdue first, then priority, then due date.
- ✅ **Check:** test the sort order with a fake clock (`lambda: datetime(2026, 12, 2, 9, 0)`).

### Milestone 5 - A first CLI (Day 48)
- `cli.py` with an argparse parser and two subcommands: `add` and `list`.
- `main(argv) -> int` returns an exit code. `main.py` calls `sys.exit(main())`.
- Print tasks in a simple aligned table (f-string padding: `f"{text:<20}"`).
- ✅ **Check:** `python main.py add Buy milk` then `python main.py list` shows it.

### Milestone 6 - Every command (Days 15, 16)
- Add `show`, `done`, `undo`, `edit`, `delete`, `search`, `stats`, `clear`.
- `done 1 2 3` should keep going if one id is missing.
- ✅ **Check:** walk through every command by hand on a `--db practice.db` file.

### Milestone 7 - Errors and exit codes (Day 22)
- Add `TaskNotFoundError` and `StorageError` with an `exit_code` attribute each.
- Catch `TaskManagerError` once in `main()` and print `error: ...` to stderr.
- ✅ **Check:** `python main.py show 999; echo $?` (PowerShell: `echo $LASTEXITCODE`) prints 3.

### Milestone 8 - Polish (Days 21, 42)
- Store the database in `~/.task_manager/` by default, with `--db` and an environment-variable override.
- Add logging with a `-v/--verbose` flag.
- Add `__main__.py` so `python -m your_package` works.
- ✅ **Check:** run the app from a different folder. Your tasks are still there.

### Milestone 9 - Tests (Day 41)
- One test file per module. Use `":memory:"` databases and a fake clock.
- Test the CLI end to end by passing `io.StringIO` objects as stdout/stderr.
- ✅ **Check:** `python -m unittest -v` is all green, and you trust your code enough to refactor it.

---

## 🚀 Stretch goals

🟡 **Intermediate**
- `export` / `import` commands for CSV and JSON (Day 23).
- Colour the output with ANSI escape codes, and add a `--no-color` flag.
- A `notes` field for longer descriptions (practise a schema migration to version 2!).
- `list --format json` for machine-readable output.

🔴 **Pro**
- **Recurring tasks** (`--repeat weekly`): completing one creates the next.
- **Sub-tasks** with a `parent_id` foreign key and an indented tree view.
- **Undo history:** record every change in an `events` table (event sourcing).
- **Full-text search** with SQLite's FTS5 extension.
- **A web front end** reusing `TaskService` unchanged, via `http.server` (Day 46) or a framework such as Flask or FastAPI.
- **Packaging:** add a `pyproject.toml` with a `[project.scripts]` entry so `pip install .` gives you a real `task` command (Day 40).
- **Static typing in CI:** run `mypy --strict` and `ruff` on the package (Days 39, 43).

---

## 🧠 Pro Corner

**Why not just use one big script?** A 150-line script *would* work. But
look at what the layering bought us: the tests run 113 checks in under a second
without touching the disk, the clock or a terminal; swapping SQLite for a REST
API would change one file; and every module fits on a few screens. This is the
**Single Responsibility Principle** and **Dependency Injection** in practice,
without any framework.

**Hexagonal architecture ("ports and adapters").** `service.py` is the core.
`cli.py` and `storage.py` are *adapters* that plug into it. A more formal
version would have the service depend on a `Protocol` (Day 39) such as
`TaskStore`, not on the concrete `TaskRepository` class. Try that refactor, then
write an `InMemoryTaskStore` for tests.

**SQLite in production?** SQLite handles far more than people expect: it
serves read-heavy websites with millions of rows. Its limits are many
*concurrent writers* and network file systems. For a single-user CLI it is
the perfect choice: zero setup, one file, ACID transactions.

**Time zones.** This app stores *naive local* timestamps, which is fine for a
personal tool. A multi-user or server app should store **UTC** (timezone-aware
`datetime`s, Day 24) and convert to local time only for display.

---

## 💼 Interview questions

<details>
<summary><b>Q1. Why separate the service layer from the CLI and the database?</b></summary>

Separation of concerns: each part can be understood, tested and replaced on its
own. The business rules (sorting, completion, validation) live in one place and
can be reused by any interface. Tests can exercise the rules without a terminal
or a real database.
</details>

<details>
<summary><b>Q2. How does this app prevent SQL injection?</b></summary>

Every user-supplied value is passed through `?` placeholders, so the driver sends
values separately from the SQL text. The only dynamically built SQL is assembled
from fixed fragments written in the code, never from user input. LIKE wildcards
(`%`, `_`) in search text are escaped too, so they match literally.
</details>

<details>
<summary><b>Q3. How do you test code that depends on the current date?</b></summary>

Inject the clock. `TaskService` takes a `clock` function (default `datetime.now`).
Tests pass `lambda: datetime(2026, 12, 2, 9, 0)` and can even move time forward by
changing the value the lambda returns. Alternatives are `unittest.mock.patch` or
libraries like `freezegun`, but injection is the simplest and most explicit.
</details>

<details>
<summary><b>Q4. Why is <code>Task</code> frozen, and how do you "change" one?</b></summary>

Immutable objects can't be modified unexpectedly by other code, are safe to share,
and are easier to reason about. To change one, create a modified copy with
`dataclasses.replace(task, title="New")`. That also re-runs `__post_init__`
validation on the new values.
</details>

<details>
<summary><b>Q5. What's the difference between <code>None</code> and a sentinel like <code>UNSET</code>?</b></summary>

Sometimes `None` is a meaningful value. Here `due=None` means "remove the due
date". A separate sentinel object means "the caller didn't pass this argument".
That gives three states: leave alone, clear, or set.
</details>

---

## ✅ Checklist

- [ ] I ran `python main.py --demo` and `python -m unittest -v`
- [ ] I can explain what each of the four layers does and why they're separate
- [ ] I traced one command (`done 3`) from `main.py` all the way to the SQL and back
- [ ] I added my own real tasks and used the app for a day
- [ ] (Builder) I completed milestones 1-5 in my own folder
- [ ] (Pro) I completed all 9 milestones and at least one 🔴 stretch goal

---

## 🎓 What you've learned in 50 days

Look how far you've come:

| Phase | You can now... |
|-------|----------------|
| **1 - Foundations** | write programs with variables, strings, conditions, loops, lists and tuples |
| **2 - Data structures & functions** | organise data in dicts and sets, write clean functions, closures and recursion, and split code into modules |
| **3 - Files & the standard library** | read and write files, CSV and JSON, handle errors, work with dates and regular expressions, and use generators, decorators and context managers |
| **4 - Object-oriented Python** | design classes with inheritance, magic methods, properties, dataclasses and enums |
| **5 - Professional Python** | add type hints, manage environments, write tests, debug and log, follow PEP 8, and use threads, processes and asyncio |
| **6 - Applied Python** | talk to HTTP APIs and SQLite databases, automate tasks, profile code, and build a complete application |

## 🧭 Where to go next

- **Web development:** [Flask](https://flask.palletsprojects.com/), [FastAPI](https://fastapi.tiangolo.com/), [Django](https://www.djangoproject.com/)
- **Data science and AI:** [NumPy](https://numpy.org/), [pandas](https://pandas.pydata.org/), [Matplotlib](https://matplotlib.org/), [scikit-learn](https://scikit-learn.org/), Jupyter notebooks
- **Automation and scripting:** [Requests](https://requests.readthedocs.io/), [Typer](https://typer.tiangolo.com/), [Rich](https://rich.readthedocs.io/) (beautiful terminal output)
- **Testing and quality:** [pytest](https://docs.pytest.org/), [mypy](https://mypy.readthedocs.io/), [ruff](https://docs.astral.sh/ruff/)
- **Go deeper into Python:** *Fluent Python* by Luciano Ramalho, *Effective Python* by Brett Slatkin, and the [Python docs](https://docs.python.org/3/)
- **Contribute to open source:** find a project with "good first issue" labels. Your first pull request is a milestone of its own.

The best next step is to **build something you actually want**: a bot, a game,
a tool for your job, a website for a friend. You have all the skills you need to start.

**Congratulations on completing the 50 Days of Python Challenge!** 🐍🏆
If this course helped you, please ⭐ star the repo and share it with someone starting their journey.

---

## 📚 Further reading

- [`sqlite3` - DB-API 2.0 interface for SQLite](https://docs.python.org/3/library/sqlite3.html)
- [`argparse` tutorial](https://docs.python.org/3/howto/argparse.html)
- [`dataclasses`](https://docs.python.org/3/library/dataclasses.html) and [`enum`](https://docs.python.org/3/library/enum.html)
- [Logging HOWTO](https://docs.python.org/3/howto/logging.html)
- [Packaging Python projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/)
- [The Twelve-Factor App](https://12factor.net/) - configuration, logs and more for real-world apps

---

[⬅️ Day 49](../Day-49-Performance-and-Profiling/README.md) · [🏠 Course Home](../README.md)
