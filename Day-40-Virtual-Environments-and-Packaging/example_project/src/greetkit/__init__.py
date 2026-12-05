"""greetkit - a tiny example package for Day 40.

Everything listed in __all__ is the package's public API.
"""

__all__ = ["greet", "__version__"]
__version__ = "1.2.0"


def greet(name: str, excited: bool = False) -> str:
    """Return a greeting for `name`."""
    return f"Hello, {name}{'!' if excited else '.'}"
