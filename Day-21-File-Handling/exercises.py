"""
Day 21 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Every function receives a path (a string or a pathlib.Path). The self-check
creates temporary files for each test, so nothing is left on your disk.
Remember: always pass encoding="utf-8" when opening text files!

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

from pathlib import Path   # you'll want this for Exercises 6 and 7


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Write lines to a file
# -----------------------------------------------------------------------------
def write_lines(path, lines):
    """Write each string in `lines` to the file on its own line (each line
    ends with "\\n"). Replace the file if it already exists.

    write_lines("out.txt", ["a", "b"])  ->  the file contains "a\\nb\\n"
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Count the lines in a file
# -----------------------------------------------------------------------------
def count_lines(path):
    """Return how many lines the file has. An empty file has 0 lines, and
    "a\\nb" (no newline at the end) has 2 lines.

    Hint: loop over the file object - don't read it all into memory.
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Append to a log
# -----------------------------------------------------------------------------
def append_log(path, message):
    """Add `message` plus a newline to the END of the file, keeping what's
    already there. Create the file if it doesn't exist yet.

    append_log("app.log", "started"); append_log("app.log", "stopped")
    ->  the file contains "started\\nstopped\\n"
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Read numbers, skipping blanks
# -----------------------------------------------------------------------------
def read_numbers(path):
    """The file holds one whole number per line, possibly with spaces around
    it, and possibly with blank lines. Return the numbers as a list of ints.

    File contents " 10\\n\\n20 \\n  \\n-3\\n"  ->  [10, 20, -3]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Word frequencies
# -----------------------------------------------------------------------------
def word_frequencies(path):
    """Return a dict mapping each word to how many times it appears in the
    file. Words are compared in lowercase, and these punctuation characters
    are stripped from the start/end of each word:  . , ! ? ; : " ' ( )

    File contents "The cat. The DOG!\\nthe end"
    ->  {"the": 3, "cat": 1, "dog": 1, "end": 1}
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - List files by extension
# -----------------------------------------------------------------------------
def list_files_by_extension(folder, extension):
    """Return a SORTED list of the NAMES of the files (not folders) directly
    inside `folder` whose extension matches `extension`, ignoring case.
    `extension` includes the dot, e.g. ".txt". Don't look in subfolders.

    A folder with a.TXT, b.txt, c.md and a subfolder notes.txt/
    ->  list_files_by_extension(folder, ".txt") == ["a.TXT", "b.txt"]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Find the largest file in a tree
# -----------------------------------------------------------------------------
def find_largest_file(folder):
    """Search `folder` AND all of its subfolders. Return a tuple
    (relative_path, size_in_bytes) for the largest file, where relative_path
    is relative to `folder` and uses forward slashes, e.g. "src/data.bin".
    If several files share the largest size, return the one whose relative
    path comes first alphabetically. Return None if there are no files.

    Hint: Path.rglob("*"), .is_file(), .stat().st_size, .relative_to(),
    .as_posix()
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - tail: the last N lines, memory-efficiently
# -----------------------------------------------------------------------------
def tail(path, n):
    """Return the last `n` lines of the file as a list of strings WITHOUT
    their trailing newlines (like the Unix `tail` command). If the file has
    fewer than n lines, return them all. tail(path, 0) returns [].

    Pro requirement: don't store the whole file in memory - keep at most n
    lines at any time. Hint: collections.deque(iterable, maxlen=n).
    """
    pass  # TODO: write your code here


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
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
    print("Day 21 - Self-check")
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
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
