"""
Day 48 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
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
    """Return the parser for the 'greet' tool."""
    parser = argparse.ArgumentParser(prog="greet", description="Greet someone.")
    parser.add_argument("name", help="who to greet")                        # positional = required
    parser.add_argument("--times", type=int, default=1, help="how many times")  # "3" -> 3
    parser.add_argument("--shout", action="store_true", help="use CAPITALS")    # flag
    return parser
    # NOTE: argparse turns "--times" into the attribute name "times", and
    #       "--dry-run" into "dry_run" (dashes become underscores).


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - List files by extension
# -----------------------------------------------------------------------------
def list_files_by_extension(folder, ext):
    """Sorted names of files in `folder` with extension `ext` (any case)."""
    wanted = ext.lower()
    # Path(folder) accepts both str and Path. iterdir() is NOT recursive.
    return sorted(p.name for p in Path(folder).iterdir()
                  if p.is_file() and p.suffix.lower() == wanted)
    # NOTE: sorted() puts "B.TXT" before "a.txt" because uppercase letters
    #       come before lowercase ones in Unicode. Use key=str.lower for an
    #       A-to-Z order that ignores case.
    # GOTCHA: Path.glob("*.txt") is case-SENSITIVE on Linux but not on
    #         Windows - comparing .suffix.lower() behaves the same everywhere.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Read settings from environment variables
# -----------------------------------------------------------------------------
def get_setting(name, default=None):
    """Return APP_<NAME> from the environment, or `default`."""
    return os.environ.get(f"APP_{name.upper()}", default)
    # PRO TIP: environment values are ALWAYS strings. Convert explicitly:
    #     debug = get_setting("debug", "false").lower() in {"1", "true", "yes"}
    #     port = int(get_setting("port", "8000"))


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Run a child process and capture its output
# -----------------------------------------------------------------------------
def run_python(code):
    """Run `code` in a new Python process and return its stripped output."""
    result = subprocess.run(
        [sys.executable, "-c", code],   # a LIST: no shell, no quoting problems
        capture_output=True,            # collect stdout and stderr
        text=True,                      # decode bytes -> str
        check=True,                     # raise if the child fails
        timeout=30,
    )
    return result.stdout.strip()
    # NOTE: sys.executable is the full path of the Python running THIS file,
    #       so the child uses the same version (and the same virtual env).


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - File organiser with a dry-run mode
# -----------------------------------------------------------------------------
def category_for(path):
    """Return the CATEGORIES key for a file, or 'other'."""
    suffix = path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if suffix in extensions:
            return category
    return "other"


def organise(folder, dry_run=False):
    """Move files into category sub-folders; return {category: [names]}."""
    folder = Path(folder)
    plan = {}
    # sorted(...) builds the full list BEFORE we start moving files, so we
    # never change the folder while iterating over it.
    for path in sorted(folder.iterdir()):
        if not path.is_file():
            continue
        category = category_for(path)
        plan.setdefault(category, []).append(path.name)   # create the list on first use
        if not dry_run:
            target = folder / category
            target.mkdir(exist_ok=True)
            shutil.move(str(path), str(target / path.name))
    return {category: sorted(names) for category, names in plan.items()}

    # PRO VERSION: a real tool must handle NAME CLASHES (images/a.png already
    # exists). shutil.move would overwrite on some systems - check
    # `(target / path.name).exists()` first and pick a new name like "a (1).png".


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Find large files recursively
# -----------------------------------------------------------------------------
def find_large_files(folder, min_bytes):
    """Return (relative_path, size) for files >= min_bytes, biggest first."""
    folder = Path(folder)
    found = []
    for path in folder.rglob("*"):                 # rglob = every sub-folder too
        if path.is_file():
            size = path.stat().st_size
            if size >= min_bytes:
                found.append((path.relative_to(folder).as_posix(), size))
    # Sort by size descending, then path ascending: negate the size in the key.
    found.sort(key=lambda item: (-item[1], item[0]))
    return found

    # PRO TIP: for millions of files, os.scandir() is faster than pathlib
    #          because its DirEntry objects cache file-type and stat data.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - A complete, testable CLI main(argv)
# -----------------------------------------------------------------------------
def main(argv=None):
    """organise FOLDER [--dry-run] [--quiet]  ->  returns an exit code."""
    parser = argparse.ArgumentParser(prog="organise", description="Sort files into folders by type.")
    parser.add_argument("folder", type=Path, help="the folder to tidy up")
    parser.add_argument("--dry-run", action="store_true", help="show what would happen, change nothing")
    parser.add_argument("--quiet", action="store_true", help="print nothing on success")
    # argv=None makes argparse read sys.argv[1:]; tests pass a list instead.
    args = parser.parse_args(argv)

    if not args.folder.is_dir():
        # Errors go to STDERR so they don't mix with normal output.
        print(f"organise: error: {args.folder} is not a folder", file=sys.stderr)
        return 2

    plan = organise(args.folder, dry_run=args.dry_run)
    if not args.quiet:
        for category in sorted(plan):
            print(f"{category}: {len(plan[category])} file(s)")
        total = sum(len(names) for names in plan.values())
        suffix = " (dry run)" if args.dry_run else ""
        print(f"Total: {total} file(s){suffix}")
    return 0

    # In a real script, the last lines of the file would be:
    #     if __name__ == "__main__":
    #         raise SystemExit(main())
    # raise SystemExit(code) sets the process exit code for the shell.


# =============================================================================
# SELF-CHECK - proves every solution above passes.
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
    print("Day 48 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
