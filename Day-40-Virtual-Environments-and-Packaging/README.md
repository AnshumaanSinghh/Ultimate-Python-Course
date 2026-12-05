# Day 40 - Virtual Environments & Packaging

> **Phase 5 - Professional Python** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 39 - Type Hints](../Day-39-Type-Hints/README.md) · [🏠 Course Home](../README.md) · [Day 41 - Testing ➡️](../Day-41-Testing/README.md)

---

## 🎯 What you'll learn today

- Why every project should have its own **virtual environment**
- How to create, activate and leave a venv with `python -m venv`
- How to install, upgrade and remove packages with **pip**
- How `requirements.txt` makes installs **reproducible**
- How to read **semantic versions** and **version specifiers** (`==`, `>=`, `~=`)
- What a modern **`pyproject.toml`** looks like, and how a package is laid out

---

## 📖 Lesson

### 1. Why virtual environments?

Without a venv, every project on your computer shares **one** folder of installed
packages. If Project A needs Django 4.2 and Project B needs Django 5.1, installing
one breaks the other.

A **virtual environment** is a private folder of packages for **one** project:

```
project-a/.venv  ->  django 4.2
project-b/.venv  ->  django 5.1     # same computer, no conflict
```

### 2. Which Python am I running?

```python
import sys
print(sys.executable)                 # the python program running right now
print(sys.prefix != sys.base_prefix)  # True inside a virtual environment
```

When you type `python`, your terminal runs the first `python` it finds on your
**PATH**. Activating a venv puts the venv's `python` first.

### 3. Creating and using a venv

Run these in a terminal, **inside your project folder**:

```bash
python -m venv .venv            # 1. create it (once per project)

.venv\Scripts\activate          # 2a. activate - Windows (cmd / PowerShell)
source .venv/bin/activate       # 2b. activate - macOS / Linux

python -m pip install requests  # 3. install packages INTO the venv
deactivate                      # 4. leave the venv
```

Your prompt shows `(.venv)` while it's active. Add `.venv/` to `.gitignore`.
Never commit it, because it's large and specific to your machine.

> 💡 **VS Code:** press `Ctrl+Shift+P` → *Python: Select Interpreter* → pick `.venv`.
> New terminals then activate it automatically.

### 4. pip essentials

| Command | Does |
|---------|------|
| `python -m pip install requests` | Install the latest version |
| `python -m pip install "requests==2.32.3"` | Install an exact version |
| `python -m pip install --upgrade requests` | Upgrade |
| `python -m pip uninstall requests` | Remove |
| `python -m pip list` | List installed packages |
| `python -m pip show requests` | Version, location and dependencies |
| `python -m pip freeze > requirements.txt` | Save exact versions |
| `python -m pip install -r requirements.txt` | Install from that file |

Prefer `python -m pip` over plain `pip`: it guarantees you use the pip that
belongs to **this** Python.

### 5. `requirements.txt`

```text
# requirements.txt
requests==2.32.3
colorama==0.4.6
```

`==` **pins** an exact version, so your laptop, your teammate's laptop and the
server all install exactly the same thing. See
[`example_project/requirements.txt`](example_project/requirements.txt).

### 6. Semantic versioning and specifiers

Versions usually follow **MAJOR.MINOR.PATCH**:

| Bump | Meaning | Example |
|------|---------|---------|
| PATCH | Bug fixes only | 2.31.0 → 2.31.1 |
| MINOR | New features, still compatible | 2.31.1 → 2.32.0 |
| MAJOR | Breaking changes, so read the changelog | 2.32.0 → 3.0.0 |

| Specifier | Means |
|-----------|-------|
| `==2.31.0` | exactly 2.31.0 |
| `>=2.31` | 2.31 or newer |
| `>=2.31,<3` | at least 2.31, below 3 |
| `~=2.31` | "compatible release": `>=2.31` and `==2.*` |
| `!=2.30.1` | anything except 2.30.1 |

> ⚠️ Never compare versions as strings: `"1.10" > "1.9"` is `False`!

### 7. `pyproject.toml`

The modern, single configuration file for a Python project. It holds the metadata,
dependencies, command-line entry points and tool settings. Read the commented
example: [`example_project/pyproject.toml`](example_project/pyproject.toml).

```toml
[project]
name = "greetkit"
version = "1.2.0"
requires-python = ">=3.10"
dependencies = ["colorama>=0.4,<1.0"]

[project.scripts]
greet = "greetkit.cli:main"
```

### 8. A package on disk (the "src layout")

```
example_project/
├── pyproject.toml
├── requirements.txt
└── src/
    └── greetkit/
        ├── __init__.py
        └── cli.py
```

Inside an activated venv, `python -m pip install -e .` installs it in **editable**
mode: your code changes take effect without reinstalling.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Installing packages without activating the venv | They land in the global Python | Activate first, or call `.venv/bin/python -m pip ...` directly |
| `pip` and `python` belong to different Pythons | "I installed it but `import` fails!" | Always use `python -m pip` |
| Committing `.venv/` to Git | Huge repo that's broken on other machines | `.gitignore` it and commit `requirements.txt` |
| PowerShell: "running scripts is disabled" | `Activate.ps1` won't run | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| No pins in an app's requirements | It works today and breaks on next month's install | Pin with `pip freeze` or a lock file |
| Exact pins in a **library's** dependencies | Users get impossible conflicts | Libraries declare ranges (`>=2.31,<3`) |
| Naming your file `requests.py` | `import requests` imports your file | Don't shadow package names |

---

## 🧠 Pro Corner

**How a venv works.** `python -m venv .venv` creates a folder with a
`pyvenv.cfg`, a `bin/` (or `Scripts\`) with a python executable (a symlink or copy),
and an empty `site-packages`. At start-up, Python finds `pyvenv.cfg` next to its
executable, sets `sys.prefix` to the venv, and builds `sys.path` from the venv's
`site-packages` plus the base installation's standard library. "Activating" only
edits `PATH` (and the prompt). Running `.venv/bin/python` directly works without activation.

**Ranges vs locks.** `pyproject.toml` states what your code is *compatible* with
(ranges). A **lock file** records the exact versions, with hashes, that were
resolved and tested. Libraries publish ranges, and applications deploy from locks.

| Tool | Notes |
|------|-------|
| pip + `pip freeze` | Built in, simple, no real lock (freeze snapshots everything installed) |
| pip-tools (`pip-compile`) | `requirements.in` → fully pinned `requirements.txt` with hashes |
| **uv** | Very fast Rust-based pip/venv/lock/Python-version manager (`uv venv`, `uv lock`, `uv run`) |
| Poetry / PDM / Hatch | All-in-one project managers built around `pyproject.toml` |
| pipx | Install CLI *applications* (black, httpie) in their own isolated venvs |

**Dependency resolution.** pip's resolver (since 20.3) searches for one set of
versions satisfying every constraint. When a choice leads to a conflict it
**backtracks**, which can be slow for big trees. Lock files cache the answer.
Today's 🔴 exercise builds the core idea.

**Supply-chain safety.** Use `--require-hashes` with hashed requirements, review
new dependencies (typosquatting is real: `reqeusts`), and run `pip-audit` in CI
to catch known vulnerabilities.

**Wheels vs sdists.** A **wheel** (`.whl`) is a pre-built zip that installs by
unpacking. An **sdist** (`.tar.gz`) is source that must be built first. pip prefers
wheels. Build both with `python -m build`, and upload with `twine` or `uv publish`.

**PEP 668.** Many Linux distros mark the system Python "externally managed", and
`pip install` refuses with *error: externally-managed-environment*. That's on purpose:
use a venv, pipx, or your OS package manager.

**`sys.path` extras:** `PYTHONPATH`, `.pth` files in site-packages, user
site-packages (`pip install --user`) and `python -I` (isolated mode, which ignores all of them).

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each stub, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Am I in a venv? | 🟢 |
| 2 | The activate command | 🟢 |
| 3 | Parse one requirements line | 🟢 |
| 4 | Compare versions properly | 🟡 |
| 5 | Semantic version bump | 🟡 |
| 6 | Read a whole requirements file (with PEP 503 names) | 🟡 |
| 7 | Version specifiers (`==`, `>=`, `~=`, ...) | 🔴 |
| 8 | A tiny dependency resolver | 🔴 |

Then do the **real thing** in a terminal: create a venv in a scratch folder,
activate it, `python -m pip install requests`, run `python -m pip freeze`, and
`deactivate`.

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What problem does a virtual environment solve, and how does it work?</b></summary>

It isolates each project's dependencies so different projects can use different
versions without conflict. A venv is a directory with a `pyvenv.cfg` and its own
`site-packages`. When its Python starts, it sets `sys.prefix` to the venv, so
imports and installs use the venv's packages. Activation just puts its `bin/` first on `PATH`.
</details>

<details>
<summary><b>Q2. <code>requirements.txt</code> vs <code>pyproject.toml</code>?</b></summary>

`pyproject.toml` describes the project: metadata, *compatible ranges* of
dependencies, build backend and tool configuration. `requirements.txt` is
typically a flat list of *pinned* versions used to reproduce an environment
(an app's deployment). Many teams generate a pinned file or lock from `pyproject.toml`.
</details>

<details>
<summary><b>Q3. What does <code>~=1.4.2</code> mean?</b></summary>

"Compatible release": `>=1.4.2` and `==1.4.*`. Patch upgrades are allowed and
minor upgrades are not. `~=1.4` means `>=1.4` and `==1.*`.
</details>

<details>
<summary><b>Q4. Why should libraries avoid pinning exact versions?</b></summary>

A library is installed alongside other libraries. If it pins `requests==2.31.0`
and another library needs `requests>=2.32`, no valid environment exists. Libraries
declare the widest range they support. Applications pin.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I created a venv, activated it, installed a package and deactivated it
- [ ] I can explain `sys.prefix` vs `sys.base_prefix`
- [ ] I can create and install from a `requirements.txt`
- [ ] I can read `==`, `>=`, `<` and `~=` specifiers
- [ ] I read through `example_project/pyproject.toml`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges and tried `uv` or `pip-compile`

---

## 📚 Further reading

- [`venv`: Creation of virtual environments](https://docs.python.org/3/library/venv.html)
- [Installing packages using pip and virtual environments](https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/)
- [Writing your `pyproject.toml`](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)
- [Version specifiers (PEP 440)](https://packaging.python.org/en/latest/specifications/version-specifiers/)
- [Semantic Versioning](https://semver.org/)
- [uv documentation](https://docs.astral.sh/uv/)

---

[⬅️ Day 39](../Day-39-Type-Hints/README.md) · [🏠 Course Home](../README.md) · [Day 41 ➡️](../Day-41-Testing/README.md)
