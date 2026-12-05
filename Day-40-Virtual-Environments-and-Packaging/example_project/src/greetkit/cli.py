"""Command-line entry point. pyproject.toml maps the `greet` command here:

    [project.scripts]
    greet = "greetkit.cli:main"
"""

import argparse

from greetkit import __version__, greet


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="greet", description="Greet someone.")
    parser.add_argument("name", help="who to greet")
    parser.add_argument("-e", "--excited", action="store_true", help="add an exclamation mark")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    args = parser.parse_args(argv)
    print(greet(args.name, excited=args.excited))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
