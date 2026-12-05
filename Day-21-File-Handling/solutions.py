"""
Day 21 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

from collections import deque
from pathlib import Path


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Write lines to a file
# -----------------------------------------------------------------------------
def write_lines(path, lines):
    """Write each string on its own line, replacing the file."""
    # "w" creates the file or empties an existing one - exactly what we want.
    with open(path, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")      # write() never adds the newline for us

# PRO VERSION: one call, one string:
#     Path(path).write_text("".join(line + "\n" for line in lines), encoding="utf-8")
# For crash safety, write to a temp file in the same folder and os.replace()
# it over the target (see the Pro Corner in lesson.py).


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Count the lines in a file
# -----------------------------------------------------------------------------
def count_lines(path):
    """Return the number of lines, streaming the file."""
    count = 0
    with open(path, encoding="utf-8") as file:
        for _line in file:               # one line at a time - constant memory
            count += 1
    return count

# PRO VERSION: sum(1 for _ in file) inside the with block.
# GOTCHA: file.read().count("\n") gets "a\nb" wrong (1 instead of 2), because
#         the last line has no newline. Iterating counts lines, not newlines.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Append to a log
# -----------------------------------------------------------------------------
def append_log(path, message):
    """Append message + newline, creating the file if needed."""
    # "a" creates a missing file and always writes at the end.
    with open(path, "a", encoding="utf-8") as file:
        file.write(message + "\n")

# PRO TIP: real applications use the logging module (Day 42), which adds
# timestamps, levels and log rotation - and is safe to use from threads.


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Read numbers, skipping blanks
# -----------------------------------------------------------------------------
def read_numbers(path):
    """Return the ints in the file, ignoring blank lines and spaces."""
    numbers = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            text = line.strip()          # removes spaces AND the "\n"
            if text:                     # "" is falsy, so blank lines are skipped
                numbers.append(int(text))   # int(" 20 ") also works, but strip first for the blank check
    return numbers

# PRO VERSION (a comprehension with the walrus operator, 3.8+):
#     with open(path, encoding="utf-8") as file:
#         return [int(t) for line in file if (t := line.strip())]
# On Day 22 you'll add try/except ValueError to report bad lines nicely.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Word frequencies
# -----------------------------------------------------------------------------
PUNCTUATION = ".,!?;:\"'()"


def word_frequencies(path):
    """Count lowercase words, ignoring surrounding punctuation."""
    counts = {}
    with open(path, encoding="utf-8") as file:
        for line in file:
            for raw_word in line.split():          # split() handles any whitespace
                word = raw_word.strip(PUNCTUATION).lower()
                if word:                           # a lone "!" strips to ""
                    counts[word] = counts.get(word, 0) + 1
    return counts

# PRO VERSION: collections.Counter (Day 26) does the counting for you:
#     from collections import Counter
#     with open(path, encoding="utf-8") as file:
#         words = (w.strip(PUNCTUATION).lower() for line in file for w in line.split())
#         return dict(Counter(w for w in words if w))
# For real text, a regex like re.findall(r"[a-z']+", text.lower()) (Day 25)
# copes better with punctuation INSIDE tokens such as "end--really".


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - List files by extension
# -----------------------------------------------------------------------------
def list_files_by_extension(folder, extension):
    """Sorted names of files directly in folder with a matching extension."""
    wanted = extension.lower()
    return sorted(
        item.name
        for item in Path(folder).iterdir()         # direct children only
        if item.is_file() and item.suffix.lower() == wanted
    )

# WHY .suffix: "d.txt.bak".suffix is ".bak", so it's correctly excluded,
# while a simple name.endswith(".txt") check would wrongly include a FOLDER
# named "notes.txt" unless you also check is_file().
# GOTCHA: Path.glob("*.txt") is case-SENSITIVE on Linux/macOS but not on
#         Windows - comparing .suffix.lower() behaves the same everywhere.
#         (3.12 added glob(case_sensitive=...).)


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Find the largest file in a tree
# -----------------------------------------------------------------------------
def find_largest_file(folder):
    """Return (relative_posix_path, size) of the largest file, or None."""
    folder = Path(folder)
    best = None
    for path in folder.rglob("*"):                 # every file and folder, recursively
        if not path.is_file():
            continue
        candidate = (path.relative_to(folder).as_posix(), path.stat().st_size)
        # Bigger size wins; on a tie, the alphabetically smaller path wins.
        if (
            best is None
            or candidate[1] > best[1]
            or (candidate[1] == best[1] and candidate[0] < best[0])
        ):
            best = candidate
    return best

# PRO VERSION: we want "biggest size, then SMALLEST path". max() can't mix
# directions, but min() with the key (-size, path) can:
#     files = [(p.relative_to(folder).as_posix(), p.stat().st_size)
#              for p in folder.rglob("*") if p.is_file()]
#     return min(files, key=lambda f: (-f[1], f[0]), default=None)
# WHY as_posix(): str(path) uses backslashes on Windows; as_posix() gives the
# same "src/big.txt" on every OS, which keeps output and tests portable.
# PRO TIP: os.scandir()/os.walk() are faster on huge trees because the
# directory listing already includes file types (fewer stat() calls).


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - tail: the last N lines, memory-efficiently
# -----------------------------------------------------------------------------
def tail(path, n):
    """Return the last n lines without their newlines."""
    if n <= 0:
        return []
    with open(path, encoding="utf-8") as file:
        # A deque with maxlen=n automatically drops the OLDEST item when a new
        # one arrives, so it never holds more than n lines - even for a
        # 50 GB file.
        last_lines = deque(file, maxlen=n)
    return [line.rstrip("\n") for line in last_lines]

# GOTCHA: deque(maxlen=0) is legal, but handling n <= 0 up front makes the
# intent obvious and avoids reading the whole file for nothing.
# PRO VERSION: the real `tail` command is even smarter - it seeks to the END
# of the file in binary mode and reads BACKWARDS in blocks until it has found
# n newlines, so it doesn't read the whole file at all. That's O(size of the
# last n lines) instead of O(file size).


# =============================================================================
# SELF-CHECK - proves every solution above passes.
# =============================================================================
import tempfile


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


def _read(path):
    """Read a file's exact contents, without newline translation."""
    with open(path, encoding="utf-8", newline="") as file:
        return file.read().replace("\r\n", "\n")


def _make(path, text):
    """Create a file with exact contents."""
    with open(path, "w", encoding="utf-8", newline="") as file:
        file.write(text)


def _test_ex1():
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "out.txt"
        write_lines(target, ["first", "second", "third"])
        assert target.exists(), "the file was not created"
        got = _read(target)
        assert got == "first\nsecond\nthird\n", f"expected 'first\\nsecond\\nthird\\n', got {got!r}"
        write_lines(target, ["new"])
        assert _read(target) == "new\n", "writing again should REPLACE the old contents"


def _test_ex2():
    with tempfile.TemporaryDirectory() as tmp:
        cases = {"": 0, "one line\n": 1, "a\nb": 2, "a\nb\nc\n": 3, "\n\n": 2}
        for index, (text, expected) in enumerate(cases.items()):
            path = Path(tmp) / f"f{index}.txt"
            _make(path, text)
            got = count_lines(path)
            assert got == expected, f"a file containing {text!r} has {expected} line(s), got {got!r}"


def _test_ex3():
    with tempfile.TemporaryDirectory() as tmp:
        log = Path(tmp) / "app.log"
        append_log(log, "started")
        append_log(log, "working")
        append_log(log, "stopped")
        got = _read(log)
        assert got == "started\nworking\nstopped\n", f"expected three lines, got {got!r}"


def _test_ex4():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "numbers.txt"
        _make(path, " 10\n\n20 \n  \n-3\n")
        got = read_numbers(path)
        assert got == [10, 20, -3], f"expected [10, 20, -3], got {got!r}"
        empty = Path(tmp) / "empty.txt"
        _make(empty, "")
        assert read_numbers(empty) == [], "an empty file should give []"


def _test_ex5():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "story.txt"
        _make(path, 'The cat. The DOG!\nthe end ("really")')
        got = word_frequencies(path)
        expected = {"the": 3, "cat": 1, "dog": 1, "end": 1, "really": 1}
        assert got == expected, f"expected {expected}, got {got!r}"


def _test_ex6():
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for name in ["b.txt", "a.TXT", "c.md", "d.txt.bak"]:
            _make(folder / name, "x")
        (folder / "notes.txt").mkdir()          # a FOLDER that looks like a .txt file
        (folder / "sub").mkdir()
        _make(folder / "sub" / "deep.txt", "x")  # in a subfolder - must be ignored
        got = list_files_by_extension(folder, ".txt")
        assert got == ["a.TXT", "b.txt"], f"expected ['a.TXT', 'b.txt'], got {got!r}"
        assert list_files_by_extension(folder, ".py") == [], "no matches should give []"


def _test_ex7():
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        assert find_largest_file(folder) is None, "an empty folder should give None"
        (folder / "src" / "deep").mkdir(parents=True)
        _make(folder / "small.txt", "abc")
        _make(folder / "src" / "big.txt", "x" * 50)
        _make(folder / "src" / "deep" / "also_big.txt", "y" * 50)
        got = find_largest_file(folder)
        expected = ("src/big.txt", 50)
        assert got == expected, f"expected {expected} (ties -> alphabetical), got {got!r}"


def _test_ex8():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "log.txt"
        _make(path, "".join(f"line {i}\n" for i in range(1, 101)))
        got = tail(path, 3)
        assert got == ["line 98", "line 99", "line 100"], f"expected the last 3 lines, got {got!r}"
        assert tail(path, 0) == [], "tail(path, 0) should be []"
        short = Path(tmp) / "short.txt"
        _make(short, "only\ntwo")
        assert tail(short, 5) == ["only", "two"], "fewer lines than n -> return them all"


if __name__ == "__main__":
    print("Day 21 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Write lines", _test_ex1),
        _check("Exercise 2 - Count lines", _test_ex2),
        _check("Exercise 3 - Append to a log", _test_ex3),
        _check("Exercise 4 - Read numbers", _test_ex4),
        _check("Exercise 5 - Word frequencies", _test_ex5),
        _check("Exercise 6 - Files by extension", _test_ex6),
        _check("Exercise 7 - Largest file", _test_ex7),
        _check("Exercise 8 - tail", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
