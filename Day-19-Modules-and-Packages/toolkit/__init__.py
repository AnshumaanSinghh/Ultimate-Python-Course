"""
toolkit - a small example PACKAGE for Day 19.

A package is a FOLDER of modules with an __init__.py file. This file runs
the first time anyone writes `import toolkit`, and whatever it defines becomes
available as `toolkit.<name>`.

Layout:
    toolkit/
    ├── __init__.py   <- you are here: the package's "front door"
    ├── __main__.py   <- runs for `python -m toolkit`
    ├── geometry.py   <- shapes and distances
    ├── text.py       <- string helpers
    └── report.py     <- combines the two (loaded lazily, see below)
"""

# Relative imports: the leading dot means "from THIS package".
# Re-exporting the most useful functions here lets users write
#     from toolkit import slugify
# instead of the longer
#     from toolkit.text import slugify
from .geometry import circle_area, rectangle_area
from .text import slugify, word_count

# A version string is a common convention for packages.
__version__ = "1.0.0"

# __all__ lists the PUBLIC names. It controls what `from toolkit import *`
# imports, and tells readers (and tools) what the official API is.
__all__ = ["circle_area", "rectangle_area", "slugify", "word_count"]


def __getattr__(name):
    """Load rarely-used submodules only when someone asks for them.

    PRO TIP: a module-level __getattr__ (PEP 562, Python 3.7+) is called only
    when normal attribute lookup fails. Here it imports toolkit.report on
    first access, so `import toolkit` stays fast. Big libraries use this
    trick to cut start-up time.
    """
    if name == "report":
        import importlib

        return importlib.import_module(".report", __name__)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
