"""
Day 40 - Virtual Environments & Packaging
=========================================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Then try the terminal commands from the README yourself. Today is as much
   about the COMMAND LINE as it is about Python code.

This lesson creates a throw-away virtual environment in your system's temp
folder (and deletes it again). It never installs anything and never touches
the internet.

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid
"""

import hashlib
import importlib.metadata
import os
import re
import site
import subprocess
import sys
import sysconfig
import tempfile
import time
import venv
from pathlib import Path

HERE = Path(__file__).resolve().parent           # this lesson's folder
EXAMPLE = HERE / "example_project"               # the reference project next to it

# =============================================================================
# 1. THE PROBLEM VIRTUAL ENVIRONMENTS SOLVE
# =============================================================================
print("=" * 60)
print("1. Why virtual environments?")
print("=" * 60)

# Imagine two projects on one computer:
#     Project A needs  Django 4.2
#     Project B needs  Django 5.1
# Without virtual environments, both share ONE global "site-packages" folder,
# so installing one version removes the other. A VIRTUAL ENVIRONMENT (venv)
# gives each project its OWN private folder of installed packages.
print("Each project gets its own isolated set of packages:")
print("  project-a/.venv  ->  django 4.2, requests 2.31")
print("  project-b/.venv  ->  django 5.1, httpx 0.27")
print("Same computer, no conflicts.")


# =============================================================================
# 2. WHICH PYTHON AM I RUNNING?
# =============================================================================
print()
print("=" * 60)
print("2. Which Python am I running?")
print("=" * 60)

print("Version:     ", sys.version.split()[0])
print("Executable:  ", sys.executable)    # the actual python program running this file
print("prefix:      ", sys.prefix)        # where THIS environment lives
print("base_prefix: ", sys.base_prefix)   # where the ORIGINAL Python is installed

# Inside a venv, prefix points at the venv folder but base_prefix still points
# at the real installation - so comparing them tells you where you are.
in_venv = sys.prefix != sys.base_prefix
print("Running inside a virtual environment?", in_venv)
# NOTE: "python" in your terminal runs whichever python comes first on your
#       PATH. Activating a venv simply puts the venv's python first.


# =============================================================================
# 3. WHERE DO IMPORTS COME FROM?
# =============================================================================
print()
print("=" * 60)
print("3. Where do imports come from?")
print("=" * 60)

# sys.path is the list of folders Python searches, in order, for "import x".
print("The first few entries of sys.path:")
for entry in sys.path[:4]:
    print("   ", entry or "(current folder)")

# Third-party packages (installed by pip) land in "site-packages".
print("site-packages folder(s):")
for folder in site.getsitepackages():
    print("   ", folder)
# GOTCHA: the FIRST entry of sys.path is the script's own folder. A file you
#         create called "random.py" or "json.py" will shadow the real module!


# =============================================================================
# 4. CREATING A VIRTUAL ENVIRONMENT
# =============================================================================
print()
print("=" * 60)
print("4. Creating a virtual environment")
print("=" * 60)

# In real life you type these in a terminal, inside your project folder:
print("Terminal commands:")
print("  python -m venv .venv               # create it (once per project)")
print("  .venv\\Scripts\\activate             # activate on Windows")
print("  source .venv/bin/activate          # activate on macOS/Linux")
print("  deactivate                         # leave it")

# The venv module behind "python -m venv" can also be used from Python.
# We build one in a TEMPORARY folder so nothing is left behind.
try:
    with tempfile.TemporaryDirectory() as temp_dir:
        env_dir = Path(temp_dir) / "demo-venv"
        start = time.perf_counter()
        # with_pip=False skips installing pip into it, which keeps this fast.
        venv.create(env_dir, with_pip=False)
        elapsed = time.perf_counter() - start
        print(f"\nCreated a venv in {elapsed:.2f}s. It contains:")
        for item in sorted(env_dir.iterdir()):
            print("   ", item.name + ("/" if item.is_dir() else ""))
        # pyvenv.cfg is the file that MAKES a folder a venv: Python reads it at
        # start-up and sets sys.prefix to the venv folder.
        cfg_lines = (env_dir / "pyvenv.cfg").read_text(encoding="utf-8").splitlines()
        print("  pyvenv.cfg says:", [line.split(" = ")[0] for line in cfg_lines if " = " in line])

        # The venv's own python lives in Scripts\ (Windows) or bin/ (macOS/Linux).
        scripts = "Scripts" if os.name == "nt" else "bin"
        env_python = env_dir / scripts / ("python.exe" if os.name == "nt" else "python")

        # Ask the venv's python about itself. It reports that it's in a venv...
        check = "import sys; print(sys.prefix != sys.base_prefix)"
        answer = subprocess.run([str(env_python), "-c", check], capture_output=True, text=True, timeout=60)
        print("  Inside the new venv, prefix != base_prefix ->", answer.stdout.strip())
        # ...and it can't see packages installed globally (it's ISOLATED).
        check = "import importlib.util as u; print(u.find_spec('pip') is not None)"
        answer = subprocess.run([str(env_python), "-c", check], capture_output=True, text=True, timeout=60)
        print("  Can the new venv import pip?           ->", answer.stdout.strip(), "(we created it without pip)")
    print("The temporary venv has been deleted again.")
except (OSError, subprocess.SubprocessError) as error:
    # Some locked-down machines don't allow creating venvs. Don't crash the lesson.
    print("Could not create a demo venv here:", error)

# NOTE: Never commit .venv to Git (add it to .gitignore). It's big and
#       machine-specific. Commit requirements.txt / pyproject.toml instead, so
#       anyone can recreate the environment.


# =============================================================================
# 5. pip: THE PACKAGE INSTALLER
# =============================================================================
print()
print("=" * 60)
print("5. pip essentials")
print("=" * 60)

commands = [
    ("python -m pip install requests", "install the latest version"),
    ('python -m pip install "requests==2.32.3"', "install an exact version"),
    ("python -m pip install --upgrade requests", "upgrade to the newest version"),
    ("python -m pip uninstall requests", "remove a package"),
    ("python -m pip list", "show installed packages"),
    ("python -m pip show requests", "details: version, location, dependencies"),
    ("python -m pip freeze > requirements.txt", "save exact versions to a file"),
    ("python -m pip install -r requirements.txt", "install everything from that file"),
]
for command, meaning in commands:
    print(f"  {command:<44} # {meaning}")

# PRO TIP: "python -m pip" is better than plain "pip": it guarantees you use
#          the pip that belongs to THIS python, not some other one on your PATH.
try:
    print("\npip version in this Python:", importlib.metadata.version("pip"))
except importlib.metadata.PackageNotFoundError:
    print("\npip isn't installed in this Python (that's fine for this lesson).")


# =============================================================================
# 6. INSPECTING INSTALLED PACKAGES FROM PYTHON
# =============================================================================
print()
print("=" * 60)
print("6. Inspecting installed packages")
print("=" * 60)

# importlib.metadata reads the metadata pip writes for every installed package.
names = sorted({dist.metadata["Name"] for dist in importlib.metadata.distributions() if dist.metadata["Name"]},
               key=str.lower)
print(f"{len(names)} distributions are installed in this environment.")
print("The first few:", names[:5])

if "pip" in {n.lower() for n in names}:
    dist = importlib.metadata.distribution("pip")
    print("pip's summary:", dist.metadata["Summary"])
    print("pip requires Python", dist.metadata["Requires-Python"])


# =============================================================================
# 7. requirements.txt
# =============================================================================
print()
print("=" * 60)
print("7. requirements.txt")
print("=" * 60)

# A requirements file lists packages, one per line. "==" PINS an exact version,
# so everyone (and every server) installs exactly the same thing.
requirements_text = (EXAMPLE / "requirements.txt").read_text(encoding="utf-8")
pinned = {}
for line in requirements_text.splitlines():
    line = line.split("#", 1)[0].strip()      # drop comments and whitespace
    if not line or line.startswith("-"):      # skip blanks and options like -r
        continue
    name, _, version = line.partition("==")
    pinned[name.strip()] = version.strip()
print("example_project/requirements.txt pins:")
for name, version in pinned.items():
    print(f"  {name:<20} {version}")


# =============================================================================
# 8. VERSION NUMBERS AND SPECIFIERS
# =============================================================================
print()
print("=" * 60)
print("8. Semantic versioning and specifiers")
print("=" * 60)

# SEMANTIC VERSIONING:  MAJOR.MINOR.PATCH   e.g. 2.31.0
#   PATCH  bug fixes only                  2.31.0 -> 2.31.1  (safe)
#   MINOR  new features, still compatible  2.31.1 -> 2.32.0  (usually safe)
#   MAJOR  breaking changes                2.32.0 -> 3.0.0   (read the changelog!)

# GOTCHA: never compare versions as strings!
print('"1.10.0" > "1.9.0" as strings? ', "1.10.0" > "1.9.0")      # False - wrong!


def version_tuple(text):
    """Turn "1.10.0" into (1, 10, 0) so versions compare correctly."""
    return tuple(int(part) for part in text.split("."))


print("(1, 10, 0) > (1, 9, 0) as tuples?", version_tuple("1.10.0") > version_tuple("1.9.0"))  # True

specifiers = [
    ("==2.31.0", "exactly 2.31.0"),
    (">=2.31", "2.31 or newer"),
    (">=2.31,<3", "at least 2.31 but below 3 (a common library range)"),
    ("~=2.31", "compatible release: >=2.31, ==2.*"),
    ("!=2.30.1", "anything except a known-broken version"),
]
for spec, meaning in specifiers:
    print(f"  requests{spec:<12} {meaning}")
# PRO TIP: the "packaging" library (used by pip itself) implements all of this
#          properly: packaging.version.Version and packaging.specifiers.SpecifierSet.


# =============================================================================
# 9. pyproject.toml - THE MODERN PROJECT FILE
# =============================================================================
print()
print("=" * 60)
print("9. pyproject.toml")
print("=" * 60)

try:
    import tomllib                     # in the standard library since Python 3.11
except ModuleNotFoundError:
    tomllib = None

if tomllib is not None:
    with open(EXAMPLE / "pyproject.toml", "rb") as file:   # tomllib needs BINARY mode
        project = tomllib.load(file)["project"]
    print("name:            ", project["name"])
    print("version:         ", project["version"])
    print("requires-python: ", project["requires-python"])
    print("dependencies:    ", project["dependencies"])
    print("dev extras:      ", project["optional-dependencies"]["dev"])
    print("commands:        ", project["scripts"])
else:
    print("tomllib needs Python 3.11+. Open example_project/pyproject.toml to read it.")


# =============================================================================
# 10. WHAT A PACKAGE LOOKS LIKE ON DISK
# =============================================================================
print()
print("=" * 60)
print("10. Project layout")
print("=" * 60)

# Walk the example project and draw a simple tree (ASCII only).
for path in sorted(EXAMPLE.rglob("*")):
    if "__pycache__" in path.parts:
        continue
    depth = len(path.relative_to(EXAMPLE).parts) - 1
    print("  " + "    " * depth + "|-- " + path.name + ("/" if path.is_dir() else ""))
# NOTE: the "src layout" (code inside src/) stops you from accidentally
#       importing your local folder instead of the INSTALLED package in tests.


# =============================================================================
# 11. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("11. Pro corner")
print("=" * 60)

# PRO TIP: pyproject.toml declares RANGES ("what works"); a LOCK FILE records the
#          exact versions that were resolved, plus hashes ("what we tested").
#          Libraries publish ranges; applications deploy from locks.
#          Tools: pip-tools (pip-compile), uv (uv lock), Poetry, PDM.

# PRO TIP: hash-checking mode protects against tampered downloads:
#              requests==2.32.3 --hash=sha256:...
#          then:   pip install --require-hashes -r requirements.txt
#          A hash is just a fingerprint of the file's bytes:
digest = hashlib.sha256((EXAMPLE / "requirements.txt").read_bytes()).hexdigest()
print("sha256 of requirements.txt:", digest[:16] + "...")

# PRO TIP: PEP 668 - many Linux distros mark the system Python as "externally
#          managed" and pip refuses to install into it. That's a nudge to use venvs
#          (or pipx for command-line tools).
marker = Path(sysconfig.get_paths()["stdlib"]) / "EXTERNALLY-MANAGED"
print("This Python is marked EXTERNALLY-MANAGED (PEP 668)?", marker.exists())

# PRO TIP: where would pip install things? sysconfig knows the scheme:
print("purelib (pure-Python packages go here):", sysconfig.get_paths()["purelib"])

# PRO TIP: package names are NORMALISED (PEP 503): "Charset_Normalizer" and
#          "charset-normalizer" are the same project.
def normalize(name):
    return re.sub(r"[-_.]+", "-", name).lower()


print(normalize("Charset_Normalizer"), "==", normalize("charset.normalizer"))

# PRO TIP: "uv" (a fast, Rust-based pip/venv replacement) is popular:
#              uv venv  ;  uv pip install -r requirements.txt  ;  uv lock


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- A venv is a private folder of packages for ONE project")
print("- python -m venv .venv, then activate; sys.prefix != sys.base_prefix inside")
print("- python -m pip install / list / freeze / install -r requirements.txt")
print("- Pin exact versions (==) for apps; use ranges (>=, <, ~=) for libraries")
print("- pyproject.toml holds metadata, dependencies and tool settings")
print("\nNext up: Day 41 - Testing!")
