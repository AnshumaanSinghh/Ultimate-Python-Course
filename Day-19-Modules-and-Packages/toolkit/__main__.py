"""Runs when you type:   python -m toolkit   (from the Day 19 folder).

`python -m package` executes the package's __main__.py with the package
properly imported, so relative imports elsewhere in the package keep working.
This is how tools like `python -m pip` and `python -m venv` work.
"""

import toolkit
from toolkit.report import shape_report

print(f"toolkit {toolkit.__version__} - demo")
print("slugify:", toolkit.slugify("Modules & Packages, Day 19!"))
print("circle area (r=2):", round(toolkit.circle_area(2), 2))
print(shape_report("Big Wheel", 5))
