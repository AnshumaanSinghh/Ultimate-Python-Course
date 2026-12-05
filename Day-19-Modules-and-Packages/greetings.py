"""
greetings.py - a tiny module used by Day 19's lesson.

A MODULE is simply a .py file. Any other Python file in the same folder can
use what's defined here with:

    import greetings
    print(greetings.greet("Ana"))

Try running this file directly too:

    python greetings.py

and notice that the code at the bottom (under `if __name__ == "__main__":`)
only runs in that case - NOT when the module is imported.
"""

# A module-level constant. UPPER_CASE names signal "please don't change me".
DEFAULT_GREETING = "Hello"

# A leading underscore means "private - for use inside this module only".
# Python doesn't enforce it, but `from greetings import *` skips such names,
# and other developers know not to rely on them.
_EXCLAMATION = "!"


def greet(name, greeting=DEFAULT_GREETING):
    """Return a greeting such as 'Hello, Ana!'."""
    return f"{greeting}, {name}{_EXCLAMATION}"


def farewell(name):
    """Return a goodbye message."""
    return f"Goodbye, {name}. See you tomorrow{_EXCLAMATION}"


def _shout(text):
    """A private helper - an implementation detail, not part of the API."""
    return text.upper()


# NOTE: __name__ is a special variable Python sets for every module:
#   - "greetings" when this file is IMPORTED by another file
#   - "__main__"  when this file is RUN directly (python greetings.py)
if __name__ == "__main__":
    print("greetings.py is being run directly, so __name__ ==", repr(__name__))
    print(greet("World"))
    print(_shout(farewell("World")))
