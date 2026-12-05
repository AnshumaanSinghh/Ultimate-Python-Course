"""
__main__.py - lets you run the package itself:   python -m task_manager list

When you run `python -m some_package`, Python executes that package's
__main__.py file. We simply hand over to cli.main() and pass its return value
to sys.exit(), which becomes the program's exit code (0 = success).
"""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
