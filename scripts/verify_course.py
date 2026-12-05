"""
verify_course.py - check that every file in the course actually works.

Usage
-----
    python scripts/verify_course.py            # check every day
    python scripts/verify_course.py 7          # check only Day 07
    python scripts/verify_course.py 1 5 20-25  # mix single days and ranges
    python scripts/verify_course.py -v         # also show the output of failures in full

What gets checked (see CONTRIBUTING.md for the rules)
-----------------------------------------------------
1. Every .py file compiles (no syntax errors).
2. Each day runs:
      lesson.py, exercises.py, solutions.py          -> python <file>
      starter.py, solution.py, main.py (projects)    -> python <file> --demo
   Every run must exit with code 0, with no keyboard input, within the time limit.
3. solutions.py must print at least one "[PASS]" and no "[FAIL]".
4. If a day contains test*.py files, `python -m unittest discover` must pass
   and run at least one test.
5. Printed output must be encodable on a Windows (cp1252) terminal.
6. Running files must not create, delete or modify files inside the repo.
7. Every relative link in the Markdown files points to something that exists.

PRO TIP: this script only uses the standard library, runs days in parallel with
a thread pool (each run is its own subprocess, so threads are fine here), and
is what the GitHub Actions workflow in .github/workflows runs on every push.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DAY_PATTERN = re.compile(r"^Day-(\d{2})-")
TIMEOUT_SECONDS = 90

# file name -> extra command-line arguments
PLAIN_RUNS = {"lesson.py": [], "exercises.py": [], "solutions.py": []}
DEMO_RUNS = {"starter.py": ["--demo"], "solution.py": ["--demo"], "main.py": ["--demo"]}

# Folders we never look inside.
SKIP_DIRS = {"__pycache__", ".git", ".venv", "venv", ".mypy_cache", ".pytest_cache", ".ruff_cache"}

# Markdown link: [text](target) - we ignore images' alt text differences, same syntax.
LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


@dataclass
class DayResult:
    name: str
    runs: int = 0
    problems: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.problems


# -----------------------------------------------------------------------------
# Helpers
# -----------------------------------------------------------------------------
def find_days() -> list[Path]:
    """Return all day folders sorted by day number."""
    days = [p for p in ROOT.iterdir() if p.is_dir() and DAY_PATTERN.match(p.name)]
    return sorted(days, key=lambda p: p.name)


def parse_selection(tokens: list[str]) -> set[int]:
    """Turn ['1', '5', '20-25'] into {1, 5, 20, 21, ..., 25}."""
    selected: set[int] = set()
    for token in tokens:
        if "-" in token:
            start, end = token.split("-", 1)
            selected.update(range(int(start), int(end) + 1))
        else:
            selected.add(int(token))
    return selected


def iter_files(folder: Path):
    """Yield every file under folder, skipping cache/VCS folders."""
    for dirpath, dirnames, filenames in os.walk(folder):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for filename in filenames:
            yield Path(dirpath) / filename


def snapshot(folder: Path) -> dict[str, tuple[int, int]]:
    """Map relative path -> (size, mtime_ns) so we can spot leftover files."""
    result = {}
    for path in iter_files(folder):
        stat = path.stat()
        result[str(path.relative_to(folder))] = (stat.st_size, stat.st_mtime_ns)
    return result


def windows_safe(text: str) -> str | None:
    """Return the first character a cp1252 console can't print, or None."""
    for char in text:
        try:
            char.encode("cp1252")
        except UnicodeEncodeError:
            return char
    return None


def run_python(args: list[str], cwd: Path) -> subprocess.CompletedProcess:
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"   # don't litter __pycache__ folders
    env["PYTHONIOENCODING"] = "utf-8"      # capture output the same way on every OS
    env.pop("PYTHONSTARTUP", None)
    return subprocess.run(
        [sys.executable, *args],
        cwd=cwd,
        stdin=subprocess.DEVNULL,           # any input() call fails fast
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=TIMEOUT_SECONDS,
        env=env,
    )


def tail(text: str, lines: int = 15) -> str:
    chunk = text.strip().splitlines()[-lines:]
    return "\n".join("        " + line for line in chunk)


# -----------------------------------------------------------------------------
# Checks
# -----------------------------------------------------------------------------
def check_compiles(folder: Path, result: DayResult) -> None:
    for path in iter_files(folder):
        if path.suffix != ".py":
            continue
        try:
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
        except SyntaxError as error:
            result.problems.append(f"{path.relative_to(ROOT)}: SyntaxError line {error.lineno}: {error.msg}")


def check_runs(folder: Path, result: DayResult, verbose: bool) -> None:
    planned = [(name, args) for name, args in {**PLAIN_RUNS, **DEMO_RUNS}.items() if (folder / name).exists()]
    if not planned:
        result.problems.append("no runnable files (expected lesson.py/exercises.py/solutions.py or a project)")
    for name, extra in planned:
        before = snapshot(folder)
        label = f"{name} {' '.join(extra)}".strip()
        try:
            proc = run_python([name, *extra], folder)
        except subprocess.TimeoutExpired:
            result.problems.append(f"{label}: timed out after {TIMEOUT_SECONDS}s (waiting for input?)")
            continue
        result.runs += 1
        output = proc.stdout + proc.stderr
        if proc.returncode != 0:
            result.problems.append(f"{label}: exit code {proc.returncode}\n{tail(output, 40 if verbose else 15)}")
        if name == "solutions.py":
            if "[FAIL]" in proc.stdout:
                failing = [line.strip() for line in proc.stdout.splitlines() if "[FAIL]" in line]
                result.problems.append(f"{label}: solutions must pass every check:\n" + "\n".join("        " + f for f in failing))
            if "[PASS]" not in proc.stdout:
                result.problems.append(f"{label}: no [PASS] lines printed - is the self-check missing?")
        if name in ("solution.py", "main.py") and "[FAIL]" in proc.stdout:
            result.problems.append(f"{label}: printed [FAIL]")
        bad_char = windows_safe(output)
        if bad_char is not None:
            result.problems.append(
                f"{label}: prints {bad_char!r} (U+{ord(bad_char):04X}) which crashes Windows cp1252 terminals - use ASCII"
            )
        after = snapshot(folder)
        created = sorted(set(after) - set(before))
        removed = sorted(set(before) - set(after))
        changed = sorted(p for p in set(before) & set(after) if before[p] != after[p])
        for kind, paths in (("created", created), ("deleted", removed), ("modified", changed)):
            if paths:
                result.problems.append(f"{label}: {kind} files in the repo: {', '.join(paths[:5])}")


def check_tests(folder: Path, result: DayResult, verbose: bool) -> None:
    has_tests = any(p.suffix == ".py" and p.name.startswith("test") for p in iter_files(folder))
    if not has_tests:
        return
    before = snapshot(folder)
    try:
        proc = run_python(["-m", "unittest", "discover", "-s", ".", "-t", "."], folder)
    except subprocess.TimeoutExpired:
        result.problems.append(f"unittest: timed out after {TIMEOUT_SECONDS}s")
        return
    result.runs += 1
    match = re.search(r"Ran (\d+) tests?", proc.stderr)
    if proc.returncode != 0:
        result.problems.append(f"unittest: failed\n{tail(proc.stderr, 40 if verbose else 15)}")
    elif not match or int(match.group(1)) == 0:
        result.problems.append("unittest: test files exist but 0 tests ran (missing __init__.py or TestCase?)")
    after = snapshot(folder)
    created = sorted(set(after) - set(before))
    if created:
        result.problems.append(f"unittest: created files in the repo: {', '.join(created[:5])}")


def check_links(markdown_files: list[Path]) -> list[str]:
    problems = []
    for md in markdown_files:
        text = md.read_text(encoding="utf-8")
        # Ignore links inside fenced code blocks (they are examples, not real links).
        text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for target in LINK_PATTERN.findall(text):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue  # web links, mailto:, in-page anchors
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (md.parent / path_part).resolve()
            if not resolved.exists():
                problems.append(f"{md.relative_to(ROOT)}: broken link -> {target}")
    return problems


def verify_day(folder: Path, verbose: bool) -> DayResult:
    result = DayResult(folder.name)
    if not (folder / "README.md").exists():
        result.problems.append("missing README.md")
    check_compiles(folder, result)
    check_runs(folder, result, verbose)
    check_tests(folder, result, verbose)
    return result


# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------
def main() -> int:
    parser = argparse.ArgumentParser(description="Verify the Ultimate Python Course.")
    parser.add_argument("days", nargs="*", help="day numbers or ranges, e.g. 3 10-12 (default: all)")
    parser.add_argument("-v", "--verbose", action="store_true", help="show more output for failures")
    parser.add_argument("-j", "--jobs", type=int, default=os.cpu_count() or 4, help="parallel days")
    args = parser.parse_args()

    days = find_days()
    if args.days:
        wanted = parse_selection(args.days)
        days = [d for d in days if int(DAY_PATTERN.match(d.name).group(1)) in wanted]
    if not days:
        print("No matching day folders found.")
        return 1

    print(f"Verifying {len(days)} day(s) with Python {sys.version.split()[0]} ...\n")
    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        results = list(pool.map(lambda d: verify_day(d, args.verbose), days))

    for result in results:
        status = "[ OK ]" if result.ok else "[FAIL]"
        print(f"{status} {result.name}  ({result.runs} runs)")
        for problem in result.problems:
            print(f"    - {problem}")

    # Link check: whole repo when verifying everything, otherwise just the chosen days.
    md_files = [p for d in days for p in iter_files(d) if p.suffix == ".md"]
    if not args.days:
        md_files += [p for p in ROOT.glob("*.md")]
    link_problems = check_links(md_files)
    print(f"\n{'[ OK ]' if not link_problems else '[FAIL]'} Markdown links ({len(md_files)} files)")
    for problem in link_problems:
        print(f"    - {problem}")

    failed = [r for r in results if not r.ok]
    total_runs = sum(r.runs for r in results)
    print("\n" + "=" * 60)
    if failed or link_problems:
        print(f"FAILED: {len(failed)} day(s) with problems, {len(link_problems)} broken link(s).")
        return 1
    print(f"ALL GOOD: {len(results)} day(s), {total_runs} runs, every check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
