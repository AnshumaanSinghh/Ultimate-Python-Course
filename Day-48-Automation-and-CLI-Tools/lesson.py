"""
Day 48 - Automation & CLI Tools
===============================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Change values, re-run, break things on purpose. That's how you learn!

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid

Everything that touches files happens inside a TEMPORARY folder that is
deleted at the end, so running this lesson never changes your own files.
"""

import argparse
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def header(title):
    """Print a section divider."""
    print()
    print("=" * 60)
    print(title)
    print("=" * 60)


# =============================================================================
# 1. THE os MODULE AND ENVIRONMENT VARIABLES
# =============================================================================
def section_1_os():
    header("1. os - talking to the operating system")
    print(f"  Operating system:  {platform.system()}")        # Windows / Linux / Darwin (macOS)
    print(f"  Path separator:    {os.sep!r}")                  # '\\' on Windows, '/' elsewhere
    print(f"  CPU count:         {os.cpu_count()}")

    # ENVIRONMENT VARIABLES are settings the OS passes to every program.
    # os.environ works like a dict of strings.
    path_entries = os.environ.get("PATH", "").split(os.pathsep)
    print(f"  PATH has {len(path_entries)} folders where the OS looks for programs")

    # .get() with a default avoids a KeyError when the variable isn't set.
    print(f"  APP_MODE = {os.environ.get('APP_MODE', 'development')!r}   (default used)")

    # Setting a variable affects THIS program and the programs it starts.
    os.environ["APP_MODE"] = "testing"
    print(f"  APP_MODE = {os.environ['APP_MODE']!r}   (after setting it)")
    del os.environ["APP_MODE"]           # tidy up
    # PRO TIP: environment variables are THE standard place for secrets and
    #          per-machine config (API keys, database URLs) - "12-factor apps".
    #          Never hard-code secrets or commit them to Git.


# =============================================================================
# 2. pathlib - WORKING WITH PATHS AND FOLDERS
# =============================================================================
def section_2_pathlib(workspace):
    header("2. pathlib - paths, folders and searching")

    project = workspace / "project"                # "/" joins paths on EVERY OS
    (project / "src" / "utils").mkdir(parents=True, exist_ok=True)
    # parents=True creates missing parent folders; exist_ok=True means
    # "don't complain if it's already there".

    (project / "README.md").write_text("# Demo\n", encoding="utf-8")
    (project / "src" / "main.py").write_text("print('hi')\n", encoding="utf-8")
    (project / "src" / "utils" / "helpers.py").write_text("X = 1\n", encoding="utf-8")
    (project / "notes.txt").write_text("todo\n", encoding="utf-8")

    path = project / "src" / "main.py"
    print(f"  name={path.name}  stem={path.stem}  suffix={path.suffix}  parent={path.parent.name}")
    print(f"  exists? {path.exists()}  is_file? {path.is_file()}  size={path.stat().st_size} bytes")

    # iterdir() lists ONE folder; glob() matches a pattern; rglob() searches
    # recursively (all subfolders too).
    print(f"  In project/:     {sorted(p.name for p in project.iterdir())}")
    print(f"  *.txt here:      {[p.name for p in project.glob('*.txt')]}")
    py_files = sorted(p.relative_to(project).as_posix() for p in project.rglob("*.py"))
    print(f"  All .py (rglob): {py_files}")
    # NOTE: .as_posix() shows paths with "/" so the output looks the same on
    #       Windows and macOS/Linux.
    return project


# =============================================================================
# 3. shutil - COPYING, MOVING, DELETING, ARCHIVING
# =============================================================================
def section_3_shutil(workspace, project):
    header("3. shutil - high-level file operations")

    backup = workspace / "backup"
    shutil.copytree(project, backup)                      # copy a whole folder tree
    print(f"  copytree -> backup has {len(list(backup.rglob('*')))} items")

    shutil.copy2(project / "notes.txt", backup / "notes_copy.txt")   # copy2 keeps timestamps
    shutil.move(str(backup / "notes_copy.txt"), str(backup / "src" / "notes_moved.txt"))
    print(f"  moved a file into: {(backup / 'src' / 'notes_moved.txt').relative_to(workspace).as_posix()}")

    # make_archive builds a .zip (or .tar.gz) of a folder - instant backups!
    archive = shutil.make_archive(str(workspace / "project_backup"), "zip", root_dir=project)
    print(f"  make_archive created {Path(archive).name} ({Path(archive).stat().st_size} bytes)")

    shutil.rmtree(backup)                                 # delete a folder and EVERYTHING in it
    print(f"  rmtree removed the backup folder: exists? {backup.exists()}")
    # GOTCHA: rmtree has NO undo and NO recycle bin. Double-check the path
    #         (and consider a --dry-run flag) before deleting anything.

    usage = shutil.disk_usage(workspace)
    print(f"  Free disk space: {usage.free / 1e9:.1f} GB")
    print(f"  Where is python? {'found' if shutil.which('python') or shutil.which('python3') else 'not on PATH'}")


# =============================================================================
# 4. argparse - BUILDING COMMAND-LINE INTERFACES
# =============================================================================
def build_parser():
    """Describe the command line of a small 'resize' tool."""
    parser = argparse.ArgumentParser(
        prog="resize",
        description="Resize images (a demo - it doesn't really resize anything).",
    )
    # A POSITIONAL argument is required and identified by its position.
    parser.add_argument("files", nargs="+", help="one or more image files")
    # An OPTIONAL argument starts with - or -- and may have a default.
    parser.add_argument("-w", "--width", type=int, default=800, help="target width in pixels (default: 800)")
    # choices= restricts the allowed values.
    parser.add_argument("--format", choices=["jpg", "png", "webp"], default="jpg")
    # store_true makes a FLAG: present -> True, absent -> False.
    parser.add_argument("-v", "--verbose", action="store_true", help="print more details")
    return parser


def section_4_argparse():
    header("4. argparse - command-line arguments")
    parser = build_parser()

    # Normally you call parser.parse_args() with NO arguments and it reads
    # what the user typed after the script name (sys.argv[1:]). Here we pass
    # a list explicitly, as if someone typed:
    #     python resize.py cat.png dog.png --width 300 -v
    args = parser.parse_args(["cat.png", "dog.png", "--width", "300", "-v"])
    print(f"  files={args.files}  width={args.width}  format={args.format}  verbose={args.verbose}")
    # NOTE: type=int converted "300" (text) into 300 (a number) for us.

    defaults = parser.parse_args(["photo.jpg"])
    print(f"  With defaults: width={defaults.width}, format={defaults.format}, verbose={defaults.verbose}")

    # argparse writes the --help text for free:
    print("  Auto-generated help:")
    for line in parser.format_help().splitlines():
        print("    | " + line)

    # Invalid input -> argparse prints an error and exits with code 2.
    # SystemExit is an exception, so we can catch it here for the demo.
    try:
        parser.parse_args(["a.png", "--width", "huge"])
    except SystemExit as exit_info:
        print(f"  Bad --width made argparse exit with code {exit_info.code}")
    # (argparse printed its error message to stderr, just above or below.)

    # Sub-commands, like "git commit" / "git push":
    git_like = argparse.ArgumentParser(prog="todo")
    sub = git_like.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="add a task")
    add.add_argument("title")
    sub.add_parser("list", help="list tasks")
    print(f"  Sub-command parse: {vars(git_like.parse_args(['add', 'Buy milk']))}")


# =============================================================================
# 5. subprocess - RUNNING OTHER PROGRAMS
# =============================================================================
def section_5_subprocess():
    header("5. subprocess - running other programs")

    # Run another program and capture what it prints.
    # We run Python itself (sys.executable) so this works on every computer.
    result = subprocess.run(
        [sys.executable, "-c", "import sys; print('hello from a child process'); print(sys.version_info[:2])"],
        capture_output=True,     # collect stdout/stderr instead of printing them
        text=True,               # give us str instead of bytes
        timeout=30,              # never wait forever
    )
    print(f"  return code: {result.returncode}   (0 = success)")
    print(f"  stdout:      {result.stdout.strip().splitlines()}")

    # check=True raises CalledProcessError when the program fails.
    try:
        subprocess.run([sys.executable, "-c", "import sys; sys.exit(3)"], check=True, timeout=30)
    except subprocess.CalledProcessError as error:
        print(f"  CalledProcessError: exit status {error.returncode}")

    # GOTCHA: pass the command as a LIST of arguments. A single string with
    #         shell=True runs through the shell, and user input like
    #         "file.txt; rm -rf ~" would run the second command too!
    filename = "my file; echo HACKED.txt"
    safe = subprocess.run([sys.executable, "-c", "import sys; print(sys.argv[1])", filename],
                          capture_output=True, text=True, timeout=30)
    print(f"  List args keep user input as ONE argument: {safe.stdout.strip()!r}")


# =============================================================================
# 6. MINI PROJECT - A FILE ORGANISER
# =============================================================================
CATEGORIES = {
    "images": {".jpg", ".jpeg", ".png", ".gif"},
    "documents": {".pdf", ".docx", ".txt", ".md"},
    "audio": {".mp3", ".wav"},
    "archives": {".zip", ".tar", ".gz"},
}


def category_for(path):
    """Return the category name for a file, based on its extension."""
    suffix = path.suffix.lower()               # .JPG and .jpg are the same type
    for category, extensions in CATEGORIES.items():
        if suffix in extensions:
            return category
    return "other"


def organise(folder, dry_run=False):
    """Move each file in `folder` into a sub-folder named after its category.
    Returns {category: [file names]}. With dry_run=True nothing is moved."""
    plan = {}
    for path in sorted(folder.iterdir()):
        if not path.is_file():
            continue                            # leave existing sub-folders alone
        category = category_for(path)
        plan.setdefault(category, []).append(path.name)
        if not dry_run:
            target_dir = folder / category
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(path), str(target_dir / path.name))
    return plan


def organiser_main(argv):
    """The command-line entry point. Returns an exit code (0 = success)."""
    parser = argparse.ArgumentParser(prog="organise", description="Sort files into folders by type.")
    parser.add_argument("folder", type=Path, help="the folder to tidy up")
    parser.add_argument("--dry-run", action="store_true", help="show what would happen, change nothing")
    args = parser.parse_args(argv)

    if not args.folder.is_dir():
        print(f"error: {args.folder} is not a folder", file=sys.stderr)
        return 2
    plan = organise(args.folder, dry_run=args.dry_run)
    for category in sorted(plan):
        print(f"    {category:<10} {', '.join(plan[category])}")
    total = sum(len(names) for names in plan.values())
    print(f"    {'Would move' if args.dry_run else 'Moved'} {total} files")
    return 0


def section_6_file_organiser(workspace):
    header("6. Mini project - a file organiser")
    downloads = workspace / "Downloads"
    downloads.mkdir()
    for name in ["holiday.JPG", "cv.pdf", "song.mp3", "notes.txt", "backup.zip",
                 "logo.png", "mystery.xyz", "report.docx"]:
        (downloads / name).write_text("demo", encoding="utf-8")

    print("  Dry run first - always look before you leap:")
    organiser_main([str(downloads), "--dry-run"])
    print("  Now for real:")
    organiser_main([str(downloads)])
    tree = sorted(p.relative_to(downloads).as_posix() for p in downloads.rglob("*") if p.is_file())
    print(f"  Result: {tree}")


# =============================================================================
# 7. PRO CORNER
# =============================================================================
def section_7_pro_corner(workspace):
    header("7. Pro corner")

    # The testable CLI pattern: main(argv=None) returns an exit code.
    #     def main(argv=None):
    #         args = parser.parse_args(argv)   # None -> reads sys.argv[1:]
    #         ...
    #         return 0
    #     if __name__ == "__main__":
    #         raise SystemExit(main())
    # Tests call main(["--flag", "x"]) directly - no subprocess needed.
    print("  Exit codes: 0 = success, 1 = general error, 2 = bad command-line usage")

    # shlex splits a command line the way a POSIX shell would, and quotes safely.
    import shlex
    command_line = 'cp "my file.txt" backup/'
    parts = shlex.split(command_line)
    print(f"  shlex.split: {parts}")
    quoted = shlex.quote("it is; dangerous")
    print(f"  shlex.quote: {quoted}")

    # os.walk - the classic recursive walker (pathlib.rglob is often nicer).
    total_files = sum(len(files) for _, _, files in os.walk(workspace))
    print(f"  os.walk counted {total_files} files under the workspace")

    # fnmatch - shell-style wildcard matching on names.
    import fnmatch
    names = ["a.py", "b.txt", "test_a.py", "c.PY"]
    print(f"  fnmatch 'test_*.py': {fnmatch.filter(names, 'test_*.py')}")

    # Talk to a child process through stdin/stdout (a "pipe").
    upper = subprocess.run([sys.executable, "-c", "import sys; print(sys.stdin.read().upper())"],
                           input="piped text", capture_output=True, text=True, timeout=30)
    print(f"  Sent text through stdin, got back: {upper.stdout.strip()!r}")
    # PRO TIP: to run a script on a schedule use cron (macOS/Linux) or Task
    #          Scheduler (Windows); to ship a CLI, declare it in pyproject.toml
    #          under [project.scripts] so "pip install" creates a command.


# =============================================================================
# RECAP
# =============================================================================
def recap():
    header("Recap - today you learned:")
    print("- os.environ for configuration and secrets; platform/os for system info")
    print("- pathlib: mkdir(parents=True), glob/rglob, stat, relative_to")
    print("- shutil: copytree, copy2, move, rmtree (careful!), make_archive")
    print("- argparse: positionals, options, flags, choices, sub-commands, --help")
    print("- subprocess.run([...list...], capture_output=True, text=True, check=True)")
    print("- Build tools with a --dry-run and a testable main(argv) that returns 0")
    print("\nNext up: Day 49 - Performance & Profiling. See you there!")


def main():
    section_1_os()
    # Everything that creates files happens in a temporary folder that is
    # deleted automatically when the "with" block ends.
    with tempfile.TemporaryDirectory() as tmp:
        workspace = Path(tmp)
        project = section_2_pathlib(workspace)
        section_3_shutil(workspace, project)
        section_4_argparse()
        section_5_subprocess()
        section_6_file_organiser(workspace)
        section_7_pro_corner(workspace)
    recap()


if __name__ == "__main__":
    main()
