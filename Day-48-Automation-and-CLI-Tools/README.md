# Day 48 - Automation & CLI Tools

> **Phase 6 - Applied Python & Capstone** · ⏱️ ~75 min · Level: 🟡 Intermediate

[⬅️ Day 47 - Databases with SQLite](../Day-47-Databases-with-SQLite/README.md) · [🏠 Course Home](../README.md) · [Day 49 - Performance & Profiling ➡️](../Day-49-Performance-and-Profiling/README.md)

---

## 🎯 What you'll learn today

- How to read **environment variables** and system info with `os` and `platform`
- How to search, create and inspect files and folders with `pathlib`
- How to copy, move, delete and zip things with `shutil`
- How to build real **command-line interfaces** with `argparse`
- How to run other programs safely with `subprocess`
- How to put it all together in a **file organiser** tool with a `--dry-run` mode

---

## 📖 Lesson

### 1. Why automate?

If you do something on a computer more than three times (renaming photos, cleaning the
Downloads folder, backing up a project, converting files), a 30-line Python script
can do it for you, forever, in seconds. Today you'll learn the standard-library toolkit
for that.

### 2. `os` and environment variables

```python
import os, platform

platform.system()                         # 'Windows', 'Linux' or 'Darwin' (macOS)
os.environ.get("API_KEY")                 # None if it isn't set
os.environ.get("APP_MODE", "development") # with a default
```

Environment variables are the standard place for **configuration and secrets**. Set
them in your terminal (`set API_KEY=...` on Windows cmd, `$env:API_KEY="..."` in
PowerShell, `export API_KEY=...` on macOS/Linux) and keep them **out of your code**.

### 3. `pathlib`: paths that work on every OS

```python
from pathlib import Path

folder = Path("reports") / "2026"            # "/" joins paths correctly on Windows too
folder.mkdir(parents=True, exist_ok=True)    # create it (and its parents) if missing

for path in folder.glob("*.csv"):            # files in this folder
    print(path.name, path.stat().st_size)
all_python = list(Path(".").rglob("*.py"))   # recursive search
```

| Attribute / method | Example result for `Path("data/report.final.csv")` |
|--------------------|-----------------------------------------------------|
| `.name` | `report.final.csv` |
| `.stem` | `report.final` |
| `.suffix` | `.csv` |
| `.parent` | `data` |
| `.exists()`, `.is_file()`, `.is_dir()` | `True` / `False` |

### 4. `shutil`: high-level file operations

```python
import shutil

shutil.copy2("a.txt", "backup/a.txt")             # copy a file (keeps timestamps)
shutil.copytree("project", "project_backup")      # copy a whole folder
shutil.move("old_name.txt", "archive/new.txt")    # move or rename
shutil.make_archive("project_backup", "zip", "project")   # zip a folder
shutil.rmtree("temp_folder")                      # delete a folder - NO undo!
```

### 5. `argparse`: proper command-line tools

```python
import argparse

parser = argparse.ArgumentParser(description="Resize images.")
parser.add_argument("files", nargs="+", help="image files")             # positional
parser.add_argument("-w", "--width", type=int, default=800)              # option with a default
parser.add_argument("--format", choices=["jpg", "png"], default="jpg")   # limited choices
parser.add_argument("-v", "--verbose", action="store_true")              # a flag
args = parser.parse_args()          # reads what the user typed after the script name

print(args.files, args.width, args.verbose)
```

```bash
python resize.py cat.png dog.png --width 300 -v
python resize.py --help          # argparse writes the help text for you
```

> 💡 `parser.parse_args(["cat.png", "-v"])` parses a list you give it. That's how
> you **test** a CLI without typing anything.

### 6. `subprocess`: running other programs

```python
import subprocess, sys

result = subprocess.run(
    ["git", "status", "--short"],     # the command as a LIST of arguments
    capture_output=True, text=True,   # collect output as str
    check=True,                       # raise CalledProcessError if it fails
    timeout=30,                       # never wait forever
)
print(result.stdout)
```

> ⚠️ **Never** use `shell=True` with text that came from a user. `"a.txt; rm -rf ~"`
> would run *two* commands. Passing a list keeps each argument separate and safe.

### 7. Putting it together: a file organiser

`lesson.py` builds a tool that sorts a messy folder into `images/`, `documents/`,
`audio/`... sub-folders, with a `--dry-run` flag that **shows** what would happen
without touching anything. Every automation script that moves or deletes files should
have one.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Building paths with `"folder" + "\\" + name` | Breaks on macOS/Linux | `Path("folder") / name` |
| `shutil.rmtree` on the wrong path | Files deleted permanently | Print the path first, add `--dry-run`, use `send2trash` for user files |
| `subprocess.run("cmd " + user_input, shell=True)` | Command injection | Pass a list, no `shell=True` |
| No `timeout=` on `subprocess.run` | Script hangs forever if the child hangs | Always set a timeout |
| Ignoring the return code | Failures go unnoticed | `check=True` or check `result.returncode` |
| `os.environ["KEY"]` for optional settings | `KeyError` when it isn't set | `os.environ.get("KEY", default)` |
| Comparing extensions case-sensitively | `photo.JPG` isn't treated as an image | `path.suffix.lower()` |
| Modifying a folder while iterating over it | Skipped or repeated files | Collect the list first (`sorted(folder.iterdir())`) |

---

## 🧠 Pro Corner

**The testable CLI pattern.** Write `main(argv=None) -> int`: call
`parser.parse_args(argv)` (which reads `sys.argv[1:]` when `argv` is `None`) and return an
exit code. End the file with `raise SystemExit(main())`. Tests then call
`main(["--dry-run", "x"])` directly and capture output with
`contextlib.redirect_stdout`.

**Exit codes and streams.** `0` = success, `1` = failure, `2` = usage error (argparse's
convention). Print **data** to stdout and **diagnostics** to stderr, so
`tool > out.txt` captures only data. That makes your tool composable in shell pipelines.

**`subprocess` details.** `capture_output=True` buffers everything in memory. For huge
or streaming output, use `subprocess.Popen` and iterate over `proc.stdout`. On Windows,
built-in shell commands (`dir`, `copy`) aren't programs: you'd need `cmd /c`, so prefer
Python equivalents (`pathlib`, `shutil`). `shlex.split` / `shlex.quote` parse and quote
POSIX command lines safely.

**Atomic writes.** To update a file safely, write to a temporary file in the same
folder, then `os.replace(tmp, target)`. The rename is atomic, so readers never see a
half-written file, even if the script crashes.

**Shipping a CLI.** Declare it in `pyproject.toml`:

```toml
[project.scripts]
organise = "organiser.cli:main"
```

`pip install .` then creates an `organise` command (Day 40). For richer CLIs, look at
the third-party `click` and `typer` libraries, and `rich` for colourful output.

**Scheduling.** Run scripts on a timer with **cron** (macOS/Linux) or **Task Scheduler**
(Windows), or in the cloud with GitHub Actions on a `schedule:` trigger.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run:

```bash
python exercises.py
```

All file exercises run inside temporary folders, so nothing on your computer is touched.

| # | Exercise | Level |
|---|----------|-------|
| 1 | Build an argument parser | 🟢 |
| 2 | List files by extension | 🟢 |
| 3 | Read settings from environment variables | 🟢 |
| 4 | Run a child process and capture its output | 🟢 |
| 5 | File organiser with a dry-run mode | 🟡 |
| 6 | Find large files recursively | 🟡 |
| 7 | A complete, testable CLI `main(argv)` | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. Why is <code>shell=True</code> dangerous in <code>subprocess</code>?</b></summary>

The command string is interpreted by a shell, so metacharacters in user-supplied text
(`;`, `&&`, `|`, `$(...)`) can run extra commands: command injection. Passing a list
of arguments without a shell sends each one to the program as-is.
</details>

<details>
<summary><b>Q2. What's the difference between <code>os.path</code> and <code>pathlib</code>?</b></summary>

`os.path` is a set of functions operating on strings (`os.path.join`,
`os.path.splitext`). `pathlib` (3.4+) wraps paths in objects with methods and the `/`
operator (`Path("a") / "b"`, `.suffix`, `.glob()`, `.read_text()`). Most of the standard
library accepts both. `pathlib` is the modern, more readable choice.
</details>

<details>
<summary><b>Q3. How do you make a command-line tool easy to test?</b></summary>

Put the logic in functions, and have `main(argv=None)` parse
`parser.parse_args(argv)` and return an exit code instead of calling `sys.exit` deep inside.
Tests call `main([...])` with a list, use temporary directories for file work, and capture
stdout/stderr with `contextlib.redirect_stdout` / `redirect_stderr`.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can read environment variables with a default
- [ ] I can find, create, copy, move and zip files with `pathlib` and `shutil`
- [ ] I can build a CLI with positionals, options and flags
- [ ] I can run a program with `subprocess.run` safely (list args, timeout, check)
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I built the testable `main(argv)` in the 🔴 challenge

---

## 📚 Further reading

- [`argparse` tutorial](https://docs.python.org/3/howto/argparse.html)
- [`pathlib` - object-oriented filesystem paths](https://docs.python.org/3/library/pathlib.html)
- [`shutil` - high-level file operations](https://docs.python.org/3/library/shutil.html)
- [`subprocess` - subprocess management](https://docs.python.org/3/library/subprocess.html)
- [`os.environ`](https://docs.python.org/3/library/os.html#os.environ)
- [The Twelve-Factor App - Config](https://12factor.net/config)

---

[⬅️ Day 47](../Day-47-Databases-with-SQLite/README.md) · [🏠 Course Home](../README.md) · [Day 49 ➡️](../Day-49-Performance-and-Profiling/README.md)
