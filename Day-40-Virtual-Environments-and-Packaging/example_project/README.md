# greetkit (Day 40 example project)

A tiny, **reference-only** package that shows what a real, installable Python
project looks like. Nothing here runs when you run the Day 40 lesson.

```
example_project/
├── pyproject.toml          # metadata, dependencies, tool settings
├── requirements.txt        # pinned versions for reproducible installs
├── requirements-dev.txt    # extra tools for developers (-r includes the above)
├── README.md
└── src/
    └── greetkit/           # the importable package ("src layout")
        ├── __init__.py
        └── cli.py          # the `greet` command
```

Try it inside a virtual environment:

```bash
python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate
python -m pip install -e .      # editable install: code changes apply instantly
greet Ana                       # -> Hello, Ana!
deactivate
```
