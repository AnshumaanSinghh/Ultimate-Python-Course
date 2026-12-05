# Day 21 - File Handling

> **Phase 3 - Files, Errors & the Standard Library** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 20 - Project: Contact Book](../Day-20-Project-Contact-Book/README.md) · [🏠 Course Home](../README.md) · [Day 22 - Exceptions ➡️](../Day-22-Exceptions/README.md)

---

## 🎯 What you'll learn today

- How to describe file locations with **paths** using `pathlib`
- How to **write**, **read** and **append** to text files with `open()`
- What the file **modes** (`r`, `w`, `a`, `x`, `b`) mean
- Why you should **always** use a `with` block
- What **encodings** are and why `encoding="utf-8"` matters
- How to create, list, search, rename and delete **files and folders**
- How to work with **binary** files

---

## 📖 Lesson

### 1. Paths

A **path** is a file's address. The `pathlib` module represents paths as objects,
and the `/` operator joins them using the right separator for your OS:

```python
from pathlib import Path

notes = Path("notes") / "day21.txt"
print(notes.name, notes.stem, notes.suffix)   # day21.txt day21 .txt
print(notes.parent)                           # notes
print(notes.exists())                         # False (until we create it)
```

**Relative** paths (`"data/scores.txt"`) are resolved against the **current working
directory**: the folder you ran `python` from, *not* the script's folder. To find a
file next to your script, use `Path(__file__).parent / "data.txt"`.

### 2. Writing a file

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Day 21: File Handling\n")     # write() does NOT add a newline
    file.writelines(["Line two\n", "Line three\n"])
    print("print() can write to files too", file=file)
```

`open()` returns a **file object**. The `with` block closes it automatically.

### 3. Reading a file

```python
with open("notes.txt", encoding="utf-8") as file:
    content = file.read()          # the whole file as one string

with open("notes.txt", encoding="utf-8") as file:
    for line in file:              # one line at a time - memory friendly
        print(line.rstrip())       # strip the trailing "\n"
```

Other options: `file.readline()` (one line) and `file.readlines()` (a list of all lines).
Every line you read **ends with `"\n"`**, so remember to `strip()` it.

### 4. File modes

| Mode | Meaning | If the file is missing | If the file exists |
|------|---------|------------------------|--------------------|
| `"r"` | Read (default) | `FileNotFoundError` | Read from the start |
| `"w"` | Write | Created | **Emptied first!** |
| `"a"` | Append | Created | New text goes at the end |
| `"x"` | Exclusive create | Created | `FileExistsError` |
| `"r+"` | Read and write | `FileNotFoundError` | Kept |
| add `"b"` | Binary (`"rb"`, `"wb"`): bytes, not text | | |

### 5. Always use `with`

Without `with`, you must call `file.close()` yourself, and if an error happens first
the file stays open: buffered data might never be written, and on Windows the file
stays locked. `with` guarantees the file is closed, even if an exception occurs.

### 6. Encodings

Files store **bytes**. An **encoding** maps text to bytes. **UTF-8** can represent every
character in every language. If you don't pass `encoding=`, Python uses your
operating system's default, which differs between computers:

```python
Path("menu.txt").write_text("café", encoding="utf-8")
Path("menu.txt").read_text(encoding="latin-1")   # 'cafÃ©' - garbled!
```

Rule: **always write `encoding="utf-8"`** for text files.

### 7. `pathlib` shortcuts

```python
path = Path("quick.txt")
path.write_text("one\ntwo\n", encoding="utf-8")   # open + write + close
text = path.read_text(encoding="utf-8")           # open + read + close
path.is_file(), path.is_dir(), path.stat().st_size
new_path = path.rename("renamed.txt")             # rename / move
new_path.unlink(missing_ok=True)                  # delete
```

### 8. Working with folders

```python
project = Path("project")
(project / "src").mkdir(parents=True, exist_ok=True)   # create nested folders
for item in project.iterdir():                         # direct children
    print(item.name)
list(project.glob("*.md"))     # matching files in this folder
list(project.rglob("*.py"))    # matching files in ALL subfolders
```

`shutil.copy2()` copies a file, `shutil.rmtree()` deletes a folder tree (carefully!),
and `os.walk()` walks a tree folder by folder.

### 9. Binary files

Use `"rb"` and `"wb"` for images, audio, PDFs and zip files. You read and write `bytes`
and there's no encoding. `file.seek(n)` jumps to byte `n` and `file.tell()` reports the
current position. Copy big files in **chunks** so they never have to fit in memory.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Opening a file with `"w"` to add to it | All existing content is erased | Use `"a"` to append. |
| No `encoding=` argument | Works on your PC, garbles text or crashes on another | Always pass `encoding="utf-8"`. |
| Comparing lines without stripping (`line == "apple"`) | Never matches, because the line is `"apple\n"` | `line.strip() == "apple"`. |
| Relative path like `open("data.txt")` | `FileNotFoundError` when run from another folder | `Path(__file__).parent / "data.txt"`. |
| Windows path in a normal string: `"C:\new\test.txt"` | `\n` and `\t` become a newline and a tab | Use `Path`, forward slashes, or a raw string `r"C:\new\test.txt"`. |
| `file.read()` on a huge file | Uses gigabytes of memory | Loop over the file line by line, or read in chunks. |
| Forgetting `close()` without `with` | Data not saved, or the file stays locked | Use `with open(...) as file:`. |

---

## 🧠 Pro Corner

**The I/O stack.** `open()` in text mode builds three layers: a `TextIOWrapper` (decodes
bytes to `str`, translates newlines) wrapping a `BufferedReader`/`BufferedWriter`
(batches system calls in an 8 KB-ish buffer) wrapping a `FileIO` (raw OS file
descriptor). `open(path, "rb", buffering=0)` gives you the raw layer directly.

**Buffering and durability.** `write()` usually copies into a memory buffer. `flush()`
pushes the buffer to the OS, and `os.fsync(file.fileno())` asks the OS to commit it to
the physical disk. Closing a file flushes it but does **not** fsync. Databases and
package managers fsync before reporting success.

**Atomic writes.** A crash halfway through `write_text()` leaves a truncated file. The
fix: write to a temporary file **in the same directory** (`tempfile.mkstemp(dir=...)`),
flush and fsync it, then `os.replace(temp, target)`. A rename within one filesystem
is atomic on POSIX and Windows, so readers see either the old or the new file, never
half of one.

**Newline translation.** In text mode, writing `"\n"` produces `os.linesep` (`"\r\n"` on
Windows), and reading converts `"\r\n"` and `"\r"` to `"\n"` ("universal newlines").
`newline=""` disables translation. The `csv` module requires it so it can handle
quoted fields containing line breaks (Day 23).

**Default encoding.** Python 3.15 will make UTF-8 the default everywhere (PEP 686).
Until then, the default comes from the locale, which is often cp1252 on Windows.
`python -X utf8` or `PYTHONUTF8=1` opts in early, and `-X warn_default_encoding`
(PEP 597) warns when you forget `encoding=`.

**Memory-mapped and in-memory files.** `mmap` maps a file into memory for fast random
access to huge files. `io.StringIO` and `io.BytesIO` are file-like objects in RAM,
ideal for tests and for APIs that expect a file.

**Security.** Never build paths from user input without validating them:
`Path("uploads") / "../../etc/passwd"` escapes your folder. Resolve the path and
check it with `resolved.is_relative_to(base.resolve())` (3.9+).
`tempfile.mkstemp`/`NamedTemporaryFile` create files with safe permissions and
unpredictable names, which avoids race-condition attacks.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run:

```bash
python exercises.py
```

The self-check creates temporary files for every test, so nothing is left behind.

| # | Exercise | Level |
|---|----------|-------|
| 1 | Write lines to a file | 🟢 |
| 2 | Count the lines in a file | 🟢 |
| 3 | Append to a log | 🟢 |
| 4 | Read numbers, skipping blanks | 🟢 |
| 5 | Word frequencies | 🟡 |
| 6 | List files by extension | 🟡 |
| 7 | Find the largest file in a tree | 🔴 |
| 8 | `tail`: the last N lines, memory-efficiently | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What's the difference between the <code>"w"</code> and <code>"a"</code> modes?</b></summary>

Both create the file if it doesn't exist. `"w"` truncates an existing file to zero
length before writing. `"a"` keeps the contents and every write goes to the end.
</details>

<details>
<summary><b>Q2. Why use a <code>with</code> statement to open files?</b></summary>

It's a context manager: the file is closed when the block exits, whether normally or
because of an exception. That flushes buffered writes and releases the OS file handle
(and on Windows, the file lock) deterministically.
</details>

<details>
<summary><b>Q3. How would you process a 50 GB log file in Python?</b></summary>

Stream it: iterate over the file object line by line (or read fixed-size chunks in
binary mode) so only a small buffer is in memory at once. Combine with generators
(Day 27) to build a lazy processing pipeline.
</details>

<details>
<summary><b>Q4. How do you write a file so a crash can't leave it half-written?</b></summary>

Write to a temporary file in the same directory, flush and `os.fsync()` it, then
atomically swap it into place with `os.replace()`.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can build paths with `pathlib` and inspect `name`, `suffix` and `parent`
- [ ] I can read, write and append text files with `with open(..., encoding="utf-8")`
- [ ] I know what each file mode does
- [ ] I can list and search folders with `iterdir`, `glob` and `rglob`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges and tried an atomic write

---

## 📚 Further reading

- [Python tutorial - Reading and writing files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [`pathlib` - object-oriented filesystem paths](https://docs.python.org/3/library/pathlib.html)
- [`open()`](https://docs.python.org/3/library/functions.html#open) and [`io`](https://docs.python.org/3/library/io.html)
- [`shutil` - high-level file operations](https://docs.python.org/3/library/shutil.html)
- [`tempfile`](https://docs.python.org/3/library/tempfile.html)
- [PEP 686 - Make UTF-8 mode default](https://peps.python.org/pep-0686/)

---

[⬅️ Day 20](../Day-20-Project-Contact-Book/README.md) · [🏠 Course Home](../README.md) · [Day 22 ➡️](../Day-22-Exceptions/README.md)
