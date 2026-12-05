"""
Day 23 - CSV & JSON
===================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Change values, re-run, break things on purpose. That's how you learn!

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid

NOTE: This lesson writes real files, but only inside a TEMPORARY folder that
is deleted automatically at the end - so your project folder stays clean.
"""

import csv           # reading/writing CSV (tables)
import io            # io.StringIO = a "fake file" that lives in memory
import json          # converting Python objects <-> JSON text
import tempfile      # creating throw-away folders/files
from datetime import date
from pathlib import Path

# A temporary folder for this lesson. TemporaryDirectory() creates it now;
# we call .cleanup() at the very end to delete it and everything inside.
_temp = tempfile.TemporaryDirectory()
WORK_DIR = Path(_temp.name)


# =============================================================================
# 1. WHAT CSV LOOKS LIKE
# =============================================================================
print("=" * 60)
print("1. What CSV looks like")
print("=" * 60)

# A CSV file is plain text: one row per line, values separated by commas.
# The first row is usually a HEADER that names the columns.
# Notice the quoted field "Smith, John" - it contains a comma, so it's
# wrapped in quotes. Splitting on "," by hand would break it into two values!
CSV_TEXT = """name,age,city
Ana,31,Lisbon
Ben,27,Berlin
"Smith, John",45,"New York"
"""
print(CSV_TEXT)

# GOTCHA: the naive way gets the last row wrong:
naive = CSV_TEXT.splitlines()[3].split(",")
print("Naive split:", naive)          # ['"Smith', ' John"', '45', '"New York"']  <- 4 pieces!


# =============================================================================
# 2. READING CSV WITH csv.reader
# =============================================================================
print()
print("=" * 60)
print("2. Reading CSV with csv.reader")
print("=" * 60)

# Write the sample text to a real file in our temp folder.
people_path = WORK_DIR / "people.csv"
# NOTE: newline="" is REQUIRED for CSV files - the csv module handles line
#       endings itself. encoding="utf-8" avoids platform-specific surprises.
people_path.write_text(CSV_TEXT, encoding="utf-8", newline="")

with open(people_path, newline="", encoding="utf-8") as file:
    reader = csv.reader(file)       # wraps the file; gives us one LIST per row
    header = next(reader)           # next() pulls out the first row (the header)
    print("Header:", header)
    for row in reader:              # every remaining row
        print("Row:   ", row)

# GOTCHA: every value is a STRING. '31' is text, not the number 31.
#         Convert explicitly when you need numbers: int(row[1])


# =============================================================================
# 3. DictReader - ROWS AS DICTIONARIES
# =============================================================================
print()
print("=" * 60)
print("3. DictReader - rows as dictionaries")
print("=" * 60)

with open(people_path, newline="", encoding="utf-8") as file:
    # DictReader reads the header for us and uses it as dictionary keys.
    for row in csv.DictReader(file):
        age = int(row["age"])                 # convert text -> int
        print(f"{row['name']:<12} age {age:>3}  lives in {row['city']}")

# NOTE: Using names (row["age"]) instead of positions (row[1]) makes code
#       readable AND keeps working if someone reorders the columns.

# You don't need a real file at all - io.StringIO pretends text is a file.
# This is perfect for tests and for CSV text you got from somewhere else.
ages = [int(row["age"]) for row in csv.DictReader(io.StringIO(CSV_TEXT))]
print("All ages:", ages, "-> average", sum(ages) / len(ages))


# =============================================================================
# 4. WRITING CSV - writer AND DictWriter
# =============================================================================
print()
print("=" * 60)
print("4. Writing CSV")
print("=" * 60)

scores_path = WORK_DIR / "scores.csv"
rows = [
    ["player", "score"],        # header row
    ["Ana", 120],               # numbers are converted to text for you
    ["Ben", 95],
    ["O'Neil, Pat", 88],        # contains a comma -> csv will quote it
]
with open(scores_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)      # write all rows; writerow() writes just one

print("scores.csv contains:")
print(scores_path.read_text(encoding="utf-8"))

# DictWriter writes dictionaries. fieldnames sets the column ORDER.
inventory = [
    {"item": "apple", "qty": 5, "price": 0.5},
    {"item": "pear", "qty": 2, "price": 0.75},
]
buffer = io.StringIO()                      # write to memory instead of a file
writer = csv.DictWriter(buffer, fieldnames=["item", "qty", "price"])
writer.writeheader()                        # writes: item,qty,price
writer.writerows(inventory)
print("DictWriter output:")
print(buffer.getvalue())                    # getvalue() returns everything written

# GOTCHA: a dict key that isn't in fieldnames raises ValueError.
#         Pass extrasaction="ignore" to silently skip extra keys instead.


# =============================================================================
# 5. JSON - PYTHON OBJECTS <-> TEXT
# =============================================================================
print()
print("=" * 60)
print("5. JSON basics: dumps and loads")
print("=" * 60)

profile = {
    "name": "Ana",
    "age": 31,
    "skills": ["python", "sql"],
    "active": True,          # becomes true in JSON
    "manager": None,         # becomes null in JSON
}

text = json.dumps(profile)                  # dumps = dump to String
print("JSON text:", text)
print("Type of text:", type(text).__name__)  # str

restored = json.loads(text)                 # loads = load from String
print("Back to Python:", restored)
print("First skill:", restored["skills"][0])

# Pretty-printing for humans: indent adds new lines and spaces.
print("\nPretty JSON:")
print(json.dumps(profile, indent=2, sort_keys=True))

# GOTCHA: JSON is not a perfect copy of Python's types.
print("\nRound-trip surprises:")
print("  tuple ->", json.loads(json.dumps((1, 2))))        # [1, 2]  (a list!)
print("  int keys ->", json.loads(json.dumps({1: "a"})))   # {'1': 'a'} (string key!)


# =============================================================================
# 6. JSON FILES - dump AND load
# =============================================================================
print()
print("=" * 60)
print("6. JSON files: dump and load")
print("=" * 60)

settings_path = WORK_DIR / "settings.json"
settings = {"theme": "dark", "font_size": 14, "recent": ["a.py", "b.py"]}

with open(settings_path, "w", encoding="utf-8") as file:
    json.dump(settings, file, indent=2)      # no "s" -> writes to a FILE

with open(settings_path, encoding="utf-8") as file:
    loaded = json.load(file)                 # no "s" -> reads from a FILE

print("Loaded settings:", loaded)
print("Same as before?", loaded == settings)  # True

# Invalid JSON raises json.JSONDecodeError (a kind of ValueError - Day 22).
bad_text = "{'theme': 'dark'}"               # single quotes are NOT valid JSON
try:
    json.loads(bad_text)
except json.JSONDecodeError as error:
    print("Could not parse:", error.msg, "at position", error.pos)


# =============================================================================
# 7. SAVING TYPES JSON DOESN'T KNOW - default=
# =============================================================================
print()
print("=" * 60)
print("7. Custom types with default=")
print("=" * 60)

event = {"title": "Launch", "when": date(2026, 12, 2), "tags": {"python", "release"}}

try:
    json.dumps(event)
except TypeError as error:
    print("Without default=:", error)


def to_jsonable(obj):
    """Called by json for every object it can't serialise on its own."""
    if isinstance(obj, date):
        return obj.isoformat()         # date -> "2026-12-02"
    if isinstance(obj, set):
        return sorted(obj)             # set -> sorted list (stable output!)
    # Anything else: raise TypeError, which is what json expects.
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")


encoded = json.dumps(event, default=to_jsonable)
print("With default=:  ", encoded)

# Turning it back into a date is OUR job - JSON only gives us a string.
decoded = json.loads(encoded)
decoded["when"] = date.fromisoformat(decoded["when"])
print("Decoded date:   ", repr(decoded["when"]))

# PRO TIP: object_hook runs on every JSON object (dict) as it's decoded, which
#          lets you rebuild custom types automatically.
def revive(obj):
    if "when" in obj:
        obj["when"] = date.fromisoformat(obj["when"])
    return obj


print("object_hook:    ", json.loads(encoded, object_hook=revive)["when"])


# =============================================================================
# 8. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("8. Pro corner")
print("=" * 60)

# PRO TIP: csv.Sniffer guesses the delimiter of unfamiliar files.
semicolon_text = "name;score\nAna;120\nBen;95\n"
dialect = csv.Sniffer().sniff(semicolon_text)
print("Sniffed delimiter:", repr(dialect.delimiter))
print("Has header?       ", csv.Sniffer().has_header(semicolon_text))
print("Rows:             ", list(csv.reader(io.StringIO(semicolon_text), dialect)))

# PRO TIP: NaN/Infinity are NOT valid JSON, but Python writes them by default.
print("\njson.dumps(nan):", json.dumps(float("nan")))   # NaN  <- JavaScript can't parse this
try:
    json.dumps(float("nan"), allow_nan=False)
except ValueError as error:
    print("allow_nan=False:", error)

# PRO TIP: compact separators make the smallest payloads (for networks).
print("\nCompact:", json.dumps(profile, separators=(",", ":")))

# PRO TIP: ensure_ascii=False keeps non-English text readable in the output.
#          (We print the length here to keep this file's output plain ASCII.)
print("ensure_ascii=True :", json.dumps("café"))                    # "café"
print("ensure_ascii=False length:", len(json.dumps("café", ensure_ascii=False)))

# PRO TIP: Decimal keeps money exact when you parse JSON.
from decimal import Decimal

print("\nfloat parse:  ", json.loads('{"price": 0.1}')["price"] * 3)            # 0.30000000000000004
print("Decimal parse:", json.loads('{"price": 0.1}', parse_float=Decimal)["price"] * 3)  # 0.3

# PRO TIP: JSON Lines = one JSON document per line. Easy to append to and to
#          stream through without loading everything into memory.
records = [{"id": 1, "ok": True}, {"id": 2, "ok": False}]
jsonl = "\n".join(json.dumps(r) for r in records)
print("\nJSON Lines:\n" + jsonl)
print("Parsed back:", [json.loads(line) for line in jsonl.splitlines()])


# =============================================================================
# CLEAN UP + RECAP
# =============================================================================
_temp.cleanup()     # delete the temporary folder and every file inside it

print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- csv.reader / DictReader read rows; csv.writer / DictWriter write them")
print("- Open CSV files with newline='' and encoding='utf-8'")
print("- CSV values are always strings - convert them yourself")
print("- json.dumps/loads work with strings; json.dump/load work with files")
print("- Use default= (and object_hook=) for dates, sets and custom types")
print("\nNext up: Day 24 - Dates & Times.")
