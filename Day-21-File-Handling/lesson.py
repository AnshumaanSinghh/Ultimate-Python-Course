"""
Day 21 - File Handling
======================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Change values, re-run, break things on purpose. That's how you learn!

Every file this lesson creates lives in a TEMPORARY folder that is deleted
automatically at the end, so your course folder stays clean.

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid
"""

import os
import tempfile
from pathlib import Path

# A temporary folder for today's experiments. TemporaryDirectory deletes the
# folder and everything in it when we call .cleanup() at the end.
_temp = tempfile.TemporaryDirectory()
workspace = Path(_temp.name)

# =============================================================================
# 1. PATHS - WHERE A FILE LIVES
# =============================================================================
print("=" * 60)
print("1. Paths")
print("=" * 60)

# A path is a file's address. pathlib.Path is the modern way to work with them.
# The / operator JOINS path pieces - and uses the right separator on every OS
# (backslash \ on Windows, forward slash / on macOS and Linux).
notes = workspace / "notes" / "day21.txt"

print("name   :", notes.name)      # day21.txt   - the file name
print("stem   :", notes.stem)      # day21       - name without the extension
print("suffix :", notes.suffix)    # .txt        - the extension
print("parent :", notes.parent.name)   # notes   - the containing folder
print("exists?:", notes.exists())  # False - we haven't created it yet

# Relative vs absolute paths:
#   relative: "data/scores.txt"        -> relative to the CURRENT WORKING DIRECTORY
#   absolute: "C:/Users/ana/data.txt"  -> the full address from the drive/root
print("current working directory ends with:", Path.cwd().name)
print("is 'data/scores.txt' absolute?", Path("data/scores.txt").is_absolute())   # False

# GOTCHA: relative paths depend on WHERE you run python from, not where the
#         script is. To find files next to your script, use:
#             Path(__file__).parent / "data.txt"


# =============================================================================
# 2. WRITING A FILE
# =============================================================================
print()
print("=" * 60)
print("2. Writing a file")
print("=" * 60)

notes.parent.mkdir(parents=True, exist_ok=True)   # create the notes/ folder

# open(path, mode, encoding) returns a FILE OBJECT.
# mode "w" = write: creates the file, or EMPTIES it if it already exists.
# `with` closes the file automatically when the indented block ends.
with open(notes, "w", encoding="utf-8") as file:
    file.write("Day 21: File Handling\n")       # write() does NOT add a newline
    file.write("Files outlive your program.\n")
    file.writelines(["Line three\n", "Line four\n"])   # several strings at once
    print("print() can write to files too!", file=file)   # print adds the \n

print("wrote", notes.name, "->", notes.stat().st_size, "bytes")
print("closed after the with block?", file.closed)   # True


# =============================================================================
# 3. READING A FILE
# =============================================================================
print()
print("=" * 60)
print("3. Reading a file")
print("=" * 60)

# mode "r" = read (it's the default mode, but being explicit is clearer).
with open(notes, "r", encoding="utf-8") as file:
    content = file.read()                # the WHOLE file as one string
print("read() ->", repr(content[:40]), "...")

with open(notes, encoding="utf-8") as file:
    first = file.readline()              # ONE line, including its "\n"
    second = file.readline()
print("readline() ->", repr(first))
print("readline() ->", repr(second))

with open(notes, encoding="utf-8") as file:
    lines = file.readlines()             # a LIST of all lines
print("readlines() ->", len(lines), "lines")

# The best way for most files: loop over the file object. It reads ONE line
# at a time, so even a 10 GB log file uses almost no memory.
print("Looping line by line:")
with open(notes, encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(f"  {number}: {line.rstrip()}")   # rstrip() removes the trailing "\n"

# GOTCHA: every line you read ends with "\n" (except maybe the last one).
#         Forgetting .rstrip("\n") or .strip() causes "invisible" bugs,
#         e.g. "apple\n" == "apple" is False.


# =============================================================================
# 4. FILE MODES
# =============================================================================
print()
print("=" * 60)
print("4. File modes")
print("=" * 60)

# | mode | meaning                                   | file missing? | existing content |
# |------|-------------------------------------------|---------------|------------------|
# | "r"  | read                                      | error         | kept             |
# | "w"  | write                                     | created       | ERASED           |
# | "a"  | append (add to the end)                   | created       | kept             |
# | "x"  | exclusive create                          | created       | error if exists  |
# | "r+" | read and write                            | error         | kept             |
# | +"b" | binary, e.g. "rb", "wb" (bytes, not text) |               |                  |

log = workspace / "app.log"
for message in ["started", "loaded settings", "finished"]:
    with open(log, "a", encoding="utf-8") as file:   # "a" keeps what's there
        file.write(message + "\n")
print("append mode ->", log.read_text(encoding="utf-8").splitlines())

with open(log, "w", encoding="utf-8") as file:       # "w" wipes it first!
    file.write("fresh start\n")
print("write mode  ->", log.read_text(encoding="utf-8").splitlines())

try:
    with open(log, "x", encoding="utf-8") as file:   # refuses to overwrite
        file.write("never written")
except FileExistsError as error:
    print("x mode      -> FileExistsError:", error.strerror)

try:
    open(workspace / "missing.txt", encoding="utf-8")
except FileNotFoundError as error:
    print("r mode      -> FileNotFoundError:", error.strerror)


# =============================================================================
# 5. WHY ALWAYS USE with?
# =============================================================================
print()
print("=" * 60)
print("5. Why always use with?")
print("=" * 60)

# Without `with`, YOU must call close() - and if an error happens before it,
# the file stays open (data may not be written, and on Windows the file
# stays locked).
file = open(log, encoding="utf-8")
print("manually opened, closed?", file.closed)   # False
file.close()
print("after close(), closed?  ", file.closed)   # True

# `with` guarantees the close, even when an exception occurs inside the block.
try:
    with open(log, encoding="utf-8") as file:
        raise ValueError("something went wrong mid-read")
except ValueError:
    pass
print("closed even after an error?", file.closed)  # True
# NOTE: you'll learn to build your own `with`-compatible objects on Day 29.


# =============================================================================
# 6. ENCODINGS - TEXT IS STORED AS BYTES
# =============================================================================
print()
print("=" * 60)
print("6. Encodings")
print("=" * 60)

# Computers store bytes. An ENCODING maps characters to bytes. UTF-8 can
# store every character in every language, so always ask for it explicitly.
menu = workspace / "menu.txt"
menu.write_text("café crème - 3.50\n", encoding="utf-8")
print("utf-8 bytes:", menu.read_bytes())          # é takes TWO bytes in UTF-8

print("read as utf-8  ->", menu.read_text(encoding="utf-8").strip())
print("read as latin-1->", menu.read_text(encoding="latin-1").strip())   # garbled!

# GOTCHA: if you leave out encoding=..., Python uses the operating system's
#         default (often cp1252 on Windows, UTF-8 elsewhere). The same code
#         then works on one computer and breaks on another. Always pass it.

# errors="replace" swaps undecodable bytes for a placeholder instead of crashing.
broken = workspace / "broken.txt"
broken.write_bytes(b"ok \xff\xfe bytes")          # not valid UTF-8
print("errors='replace' ->", ascii(broken.read_text(encoding="utf-8", errors="replace")))


# =============================================================================
# 7. PATHLIB SHORTCUTS
# =============================================================================
print()
print("=" * 60)
print("7. pathlib shortcuts")
print("=" * 60)

quick = workspace / "quick.txt"
quick.write_text("one\ntwo\nthree\n", encoding="utf-8")   # open + write + close
text = quick.read_text(encoding="utf-8")                   # open + read + close
print("read_text ->", text.splitlines())
print("is_file?", quick.is_file(), "| is_dir?", quick.is_dir())
print("size:", quick.stat().st_size, "bytes")

renamed = quick.rename(workspace / "renamed.txt")   # rename/move; returns the new path
print("renamed to:", renamed.name, "| old still exists?", quick.exists())

renamed.unlink()                                    # delete the file
print("after unlink, exists?", renamed.exists())
renamed.unlink(missing_ok=True)                     # no error if already gone (3.8+)


# =============================================================================
# 8. WORKING WITH FOLDERS
# =============================================================================
print()
print("=" * 60)
print("8. Working with folders")
print("=" * 60)

project = workspace / "project"
(project / "src").mkdir(parents=True)               # parents=True: create missing parents too
(project / "docs").mkdir()
(project / "src" / "main.py").write_text("print('hi')\n", encoding="utf-8")
(project / "src" / "utils.py").write_text("# helpers\n", encoding="utf-8")
(project / "docs" / "guide.md").write_text("# Guide\n", encoding="utf-8")
(project / "README.md").write_text("# Project\n", encoding="utf-8")

# iterdir(): what's directly inside a folder (sorted for a stable order)
print("iterdir:", sorted(p.name for p in project.iterdir()))

# glob(): match a pattern in ONE folder; rglob(): search ALL subfolders
print("*.md here      :", sorted(p.name for p in project.glob("*.md")))
print("all .py (rglob):", sorted(p.relative_to(project).as_posix() for p in project.rglob("*.py")))

# Walk the whole tree, printing an indented outline.
def show_tree(folder, depth=0):
    for path in sorted(folder.iterdir()):
        marker = "/" if path.is_dir() else ""
        print("    " * depth + path.name + marker)
        if path.is_dir():
            show_tree(path, depth + 1)       # recursion from Day 18!


show_tree(project)

# PRO TIP: os.walk() is the classic alternative and gives (folder, subfolders,
#          files) tuples - fast for huge trees. shutil.rmtree(folder) deletes a
#          folder and everything in it (careful!), shutil.copy2() copies files.
total = sum(len(files) for _folder, _subfolders, files in os.walk(project))
print("os.walk counted", total, "files")


# =============================================================================
# 9. BINARY FILES, seek AND tell
# =============================================================================
print()
print("=" * 60)
print("9. Binary files")
print("=" * 60)

# "b" modes read/write raw BYTES - for images, audio, zip files... No encoding.
data_file = workspace / "data.bin"
with open(data_file, "wb") as file:
    file.write(bytes([0, 1, 2, 250, 255]))
    file.write(b"PNG?")                       # b"..." is a bytes literal

with open(data_file, "rb") as file:
    print("first 3 bytes :", list(file.read(3)))   # read(n) reads n bytes
    print("position now  :", file.tell())          # 3 - where we are in the file
    file.seek(5)                                   # jump to byte 5
    print("from byte 5   :", file.read())          # b'PNG?'

# Copy any file in chunks - works for files bigger than your memory:
copy = workspace / "copy.bin"
with open(data_file, "rb") as source, open(copy, "wb") as target:
    while chunk := source.read(4):     # := assigns and tests in one go (3.8+)
        target.write(chunk)
print("copy identical?", copy.read_bytes() == data_file.read_bytes())   # True


# =============================================================================
# 10. PRO CORNER - layers, buffering, newlines and atomic writes
# =============================================================================
print()
print("=" * 60)
print("10. Pro corner")
print("=" * 60)

import io

# PRO TIP: open() builds a stack of objects:
#          TextIOWrapper (str <-> bytes) -> BufferedWriter (buffer) -> FileIO (OS calls)
with open(workspace / "layers.txt", "w", encoding="utf-8") as file:
    print("text layer   :", type(file).__name__)
    print("buffer layer :", type(file.buffer).__name__)
    print("raw layer    :", type(file.buffer.raw).__name__)
print("default buffer size:", io.DEFAULT_BUFFER_SIZE, "bytes")

# PRO TIP: writes sit in a memory buffer until it fills, the file closes, or
#          you call flush(). flush() hands data to the OS; os.fsync() asks
#          the OS to put it on the physical disk (needed for crash safety).

# PRO TIP: newline translation. In text mode, "\n" is written as the OS line
#          ending ("\r\n" on Windows) unless you pass newline="\n" or "".
#          When READING, "\r\n" and "\r" are turned into "\n" by default.
#          The csv module requires newline="" (Day 23) to handle this itself.
crlf = workspace / "crlf.txt"
crlf.write_bytes(b"windows\r\nline endings\r\n")
print("bytes on disk:", crlf.read_bytes())
with open(crlf, encoding="utf-8") as file:
    print("text mode    :", repr(file.read()))            # \r\n became \n
with open(crlf, encoding="utf-8", newline="") as file:
    print("newline=''   :", repr(file.read()))            # untouched

# PRO TIP: atomic writes - never leave a half-written file if you crash.
#          Write to a temp file in the SAME folder, then os.replace() it over
#          the target. os.replace is atomic on the same filesystem.
settings = workspace / "settings.json"
settings.write_text('{"theme": "light"}', encoding="utf-8")
fd, temp_name = tempfile.mkstemp(dir=workspace, suffix=".tmp")
with os.fdopen(fd, "w", encoding="utf-8") as file:
    file.write('{"theme": "dark"}')
os.replace(temp_name, settings)
print("atomically updated:", settings.read_text(encoding="utf-8"))

# PRO TIP: io.StringIO is an in-memory text file - perfect for tests, or for
#          functions that expect a file object.
fake_file = io.StringIO("alpha\nbeta\n")
print("StringIO lines:", [line.strip() for line in fake_file])


# =============================================================================
# CLEAN UP AND RECAP
# =============================================================================
_temp.cleanup()     # delete the temporary folder and everything in it
print()
print("temporary workspace removed?", not workspace.exists())

print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- pathlib.Path builds paths with / and inspects name, suffix, parent")
print("- open(path, mode, encoding='utf-8') inside a with block - always")
print("- Modes: r read, w overwrite, a append, x create-only, b binary")
print("- Loop over a file object to read huge files line by line")
print("- read_text/write_text, mkdir, iterdir, glob/rglob, rename, unlink")
print("- Always pass encoding='utf-8'; write atomically with os.replace")
print("\nNext up: Day 22 - Exceptions. See you there!")
