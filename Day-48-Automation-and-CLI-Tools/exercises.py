"""
Day 48 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass. File tests
   run inside temporary folders, so nothing on your computer is touched.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

CATEGORIES = {
    "images": {".jpg", ".jpeg", ".png", ".gif"},
    "documents": {".pdf", ".docx", ".txt"},
    "audio": {".mp3", ".wav"},
}


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Build an argument parser
# -----------------------------------------------------------------------------
def build_parser():
    """Return an argparse.ArgumentParser (prog="greet") with:
        name       a positional argument
        --times    an int option, default 1
        --shout    a flag (True when given, False otherwise)

    >>> build_parser().parse_args(["Ana", "--times", "3", "--shout"])
    Namespace(name='Ana', times=3, shout=True)
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - List files by extension
# -----------------------------------------------------------------------------
def list_files_by_extension(folder, ext):
    """Return a SORTED list of the NAMES of files directly inside `folder`
    (not in sub-folders) whose extension matches `ext`, ignoring case.
    `folder` may be a str or a Path; `ext` looks like ".txt".

    >>> list_files_by_extension(folder, ".txt")      # folder has a.txt, B.TXT, c.md
    ['B.TXT', 'a.txt']
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Read settings from environment variables
# -----------------------------------------------------------------------------
def get_setting(name, default=None):
    """Return the environment variable "APP_" + name in UPPER case, or
    `default` if it isn't set.

    >>> os.environ["APP_COLOR"] = "blue"
    >>> get_setting("color")
    'blue'
    >>> get_setting("missing", "fallback")
    'fallback'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Run a child process and capture its output
# -----------------------------------------------------------------------------
def run_python(code):
    """Run `code` in a NEW Python process (sys.executable, "-c", code) with
    subprocess.run, and return what it printed, with surrounding whitespace
    stripped. Use a timeout of 30 seconds.

    >>> run_python("print(6 * 7)")
    '42'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - File organiser with a dry-run mode
# -----------------------------------------------------------------------------
def organise(folder, dry_run=False):
    """Move every FILE directly inside `folder` into a sub-folder named after
    its category in CATEGORIES (compare extensions in lower case). Files with
    unknown extensions go into "other". Leave existing sub-folders alone.

    Return a dict {category: sorted list of file names}, e.g.
        {"images": ["a.PNG", "b.jpg"], "other": ["x.zzz"]}
    With dry_run=True, return the same dict but DON'T move anything.
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Find large files recursively
# -----------------------------------------------------------------------------
def find_large_files(folder, min_bytes):
    """Search `folder` and ALL its sub-folders for files of at least
    `min_bytes` bytes. Return a list of (relative_path, size) tuples, where
    relative_path is relative to `folder` and uses "/" (hint: .as_posix()).
    Sort biggest first; ties sorted by path.

    >>> find_large_files(folder, 100)
    [('videos/clip.mp4', 5000), ('big.log', 300)]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - A complete, testable CLI main(argv)
# -----------------------------------------------------------------------------
def main(argv=None):
    """The command line of an "organise" tool:
        organise FOLDER [--dry-run] [--quiet]

    - If FOLDER isn't an existing folder: print an error message to
      sys.stderr and return 2.
    - Otherwise run organise(FOLDER, dry_run=...) and, unless --quiet is
      given, print one line per category (sorted by name):
          images: 2 file(s)
      followed by a total line:
          Total: 5 file(s)              (or "Total: 5 file(s) (dry run)")
    - Return 0 on success.
    """
    pass  # TODO: write your code here


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
# =============================================================================
import contextlib
import io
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


def _make_files(folder, files):
    """Create {relative_path: size_in_bytes} inside folder."""
    for relative, size in files.items():
        path = Path(folder) / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"x" * size)


def _test_ex1():
    parser = build_parser()
    assert isinstance(parser, argparse.ArgumentParser), "return an argparse.ArgumentParser"
    args = parser.parse_args(["Ana", "--times", "3", "--shout"])
    assert (args.name, args.times, args.shout) == ("Ana", 3, True), f"got {args}"
    args = parser.parse_args(["Ben"])
    assert (args.name, args.times, args.shout) == ("Ben", 1, False), f"defaults should be times=1, shout=False, got {args}"


def _test_ex2():
    with tempfile.TemporaryDirectory() as tmp:
        _make_files(tmp, {"a.txt": 1, "B.TXT": 1, "c.md": 1, "sub/d.txt": 1})
        got = list_files_by_extension(tmp, ".txt")
        assert got == ["B.TXT", "a.txt"], f"expected ['B.TXT', 'a.txt'] (sorted, no sub-folders), got {got}"
        assert list_files_by_extension(Path(tmp), ".pdf") == [], "no .pdf files -> []"


def _test_ex3():
    os.environ["APP_COLOR"] = "blue"
    os.environ.pop("APP_MISSING", None)
    try:
        assert get_setting("color") == "blue", "get_setting('color') should read APP_COLOR"
        assert get_setting("missing", "fallback") == "fallback", "missing settings return the default"
        assert get_setting("missing") is None, "the default default is None"
    finally:
        del os.environ["APP_COLOR"]


def _test_ex4():
    assert run_python("print(6 * 7)") == "42", "run_python('print(6 * 7)') should return '42'"
    assert run_python("print('  spaced  ')") == "spaced", "strip the surrounding whitespace"


def _test_ex5():
    with tempfile.TemporaryDirectory() as tmp:
        _make_files(tmp, {"a.PNG": 1, "b.jpg": 1, "cv.pdf": 1, "song.mp3": 1, "x.zzz": 1, "keep/inner.txt": 1})
        expected = {"images": ["a.PNG", "b.jpg"], "documents": ["cv.pdf"], "audio": ["song.mp3"], "other": ["x.zzz"]}
        got = organise(tmp, dry_run=True)
        assert got == expected, f"expected {expected}, got {got}"
        assert (Path(tmp) / "a.PNG").exists(), "dry_run=True must not move anything"
        assert organise(Path(tmp)) == expected, "a real run returns the same dict"
        assert (Path(tmp) / "images" / "a.PNG").exists(), "a.PNG should be moved into images/"
        assert (Path(tmp) / "other" / "x.zzz").exists(), "unknown types go into other/"
        assert (Path(tmp) / "keep" / "inner.txt").exists(), "existing sub-folders are left alone"


def _test_ex6():
    with tempfile.TemporaryDirectory() as tmp:
        _make_files(tmp, {"big.log": 300, "small.txt": 10, "videos/clip.mp4": 5000, "videos/raw/a.bin": 300})
        got = find_large_files(tmp, 100)
        expected = [("videos/clip.mp4", 5000), ("big.log", 300), ("videos/raw/a.bin", 300)]
        assert got == expected, f"expected {expected}, got {got}"
        assert find_large_files(tmp, 10_000) == [], "nothing is that big"


def _test_ex7():
    with tempfile.TemporaryDirectory() as tmp:
        _make_files(tmp, {"a.png": 1, "b.jpg": 1, "c.pdf": 1})
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = main([tmp, "--dry-run"])
        assert code == 0, f"main should return 0 on success, got {code}"
        lines = out.getvalue().strip().splitlines()
        expected = ["documents: 1 file(s)", "images: 2 file(s)", "Total: 3 file(s) (dry run)"]
        assert lines == expected, f"expected output lines {expected}, got {lines}"
        assert (Path(tmp) / "a.png").exists(), "--dry-run must not move files"

        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = main([tmp, "--quiet"])
        assert code == 0 and out.getvalue() == "", "--quiet should print nothing"
        assert (Path(tmp) / "images" / "a.png").exists(), "a real run should move files"

    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        code = main([str(Path(tmp) / "does-not-exist")])
    assert code == 2, f"a missing folder should return 2, got {code}"
    assert err.getvalue().strip(), "print an error message to sys.stderr"


if __name__ == "__main__":
    print("Day 48 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Argument parser", _test_ex1),
        _check("Exercise 2 - Files by extension", _test_ex2),
        _check("Exercise 3 - Environment settings", _test_ex3),
        _check("Exercise 4 - Run a child process", _test_ex4),
        _check("Exercise 5 - File organiser", _test_ex5),
        _check("Exercise 6 - Find large files", _test_ex6),
        _check("Exercise 7 - Testable CLI main()", _test_ex7),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
