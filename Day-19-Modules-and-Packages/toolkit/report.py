"""toolkit.report - combines the other toolkit modules.

This module demonstrates RELATIVE imports inside a package:
    from .geometry import circle_area   -> a name from a sibling module
    from . import text                  -> a whole sibling module

Relative imports only work inside a package (a file run directly with
`python report.py` has no parent package, so they'd fail). That's why
packages are usually run with `python -m package` instead.
"""

from . import text
from .geometry import circle_area

__all__ = ["shape_report"]


def shape_report(name, radius):
    """Return a one-line report like 'big-wheel: area 78.54'."""
    return f"{text.slugify(name)}: area {circle_area(radius):.2f}"
