# Day 23 - CSV & JSON

> **Phase 3 - Files, Errors & the Standard Library** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 22 - Exceptions](../Day-22-Exceptions/README.md) · [🏠 Course Home](../README.md) · [Day 24 - Dates & Times ➡️](../Day-24-Dates-and-Times/README.md)

---

## 🎯 What you'll learn today

- What CSV and JSON are and when to use each one
- Reading and writing CSV with `csv.reader`, `csv.writer`, `DictReader` and `DictWriter`
- Why you must open CSV files with `newline=""`
- Converting between Python objects and JSON with `json.dumps` / `json.loads`
- Reading and writing JSON files with `json.dump` / `json.load`
- Saving objects JSON doesn't understand (dates, sets) with a custom `default=`

---

## 📖 Lesson

### 1. Two formats for data

Programs need to save data and share it with other programs. Two plain-text
formats show up everywhere:

| | **CSV** (Comma-Separated Values) | **JSON** (JavaScript Object Notation) |
|---|---|---|
| Shape | A **table**: rows and columns | **Nested** data: objects, lists, numbers, text |
| Looks like | `name,age`<br>`Ana,31` | `{"name": "Ana", "age": 31}` |
| Great for | Spreadsheets, exports, data science | Config files, web APIs, saving app state |
| Types | Everything is **text** | Strings, numbers, booleans, `null`, lists, objects |

Both modules ship with Python: `import csv` and `import json`.

### 2. Reading CSV with `csv.reader`

A CSV file is just text. You *could* split each line on commas, but real CSV
has quoted fields like `"Smith, John"` that contain commas. The `csv` module
handles all of that for you.

```python
import csv

with open("people.csv", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    header = next(reader)          # the first row is usually the column names
    for row in reader:             # each row is a LIST of strings
        print(row)
```

```
['Ana', '31', 'Lisbon']
['Ben', '27', 'Berlin']
```

> ⚠️ Every value comes back as a **string**. `'31'` is not `31`. Convert with `int()` / `float()`.

### 3. `DictReader`: rows as dictionaries

`csv.DictReader` uses the header row as keys, so you can write `row["age"]`
instead of remembering that age is column 1.

```python
with open("people.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(row["name"], "is", int(row["age"]))
```

```
Ana is 31
Ben is 27
```

### 4. Writing CSV

```python
rows = [["name", "age"], ["Ana", 31], ["Ben", 27]]
with open("out.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)        # or writer.writerow(one_row)
```

`DictWriter` writes dictionaries. You tell it the column order with `fieldnames`:

```python
people = [{"name": "Ana", "age": 31}, {"name": "Ben", "age": 27}]
with open("out.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "age"])
    writer.writeheader()
    writer.writerows(people)
```

**Why `newline=""`?** The `csv` module writes its own line endings (`\r\n`).
Without `newline=""`, Windows translates them again and you get **blank lines
between every row**. Always open CSV files with `newline=""`.

### 5. JSON: Python objects ⇄ text

| Python | JSON |
|--------|------|
| `dict` | object `{}` |
| `list`, `tuple` | array `[]` |
| `str` | string |
| `int`, `float` | number |
| `True` / `False` | `true` / `false` |
| `None` | `null` |

Two pairs of functions. The **s** stands for **string**:

```python
import json

data = {"name": "Ana", "skills": ["python", "sql"], "active": True, "boss": None}

text = json.dumps(data)                 # Python -> JSON string
print(text)
back = json.loads(text)                 # JSON string -> Python
print(back["skills"][0])
```

```
{"name": "Ana", "skills": ["python", "sql"], "active": true, "boss": null}
python
```

Pretty-print with `indent` (and keep the key order stable with `sort_keys`):

```python
print(json.dumps(data, indent=2, sort_keys=True))
```

### 6. JSON files

```python
with open("settings.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=2)      # write

with open("settings.json", encoding="utf-8") as file:
    settings = json.load(file)           # read
```

Bad JSON raises `json.JSONDecodeError` (a subclass of `ValueError`), which you
can catch like any other exception (Day 22).

### 7. Saving types JSON doesn't know

`json.dumps({"when": date(2026, 1, 1)})` raises
`TypeError: Object of type date is not JSON serializable`. Pass a **`default=`**
function. `json` calls it for any object it can't handle:

```python
from datetime import date

def to_jsonable(obj):
    if isinstance(obj, date):
        return obj.isoformat()        # "2026-01-01"
    if isinstance(obj, set):
        return sorted(obj)            # sets become lists
    raise TypeError(f"Can't serialise {type(obj).__name__}")

json.dumps({"when": date(2026, 1, 1), "tags": {"b", "a"}}, default=to_jsonable)
# '{"when": "2026-01-01", "tags": ["a", "b"]}'
```

Going the other way, `object_hook=` lets you rebuild custom objects while loading.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Opening a CSV without `newline=""` | Blank line between every row on Windows; broken quoted newlines | `open(path, "w", newline="", encoding="utf-8")` |
| Forgetting CSV values are strings | `"31" + 1` raises `TypeError`; `"10" < "9"` is `True` | Convert: `int(row["age"])` |
| Splitting lines with `line.split(",")` | Breaks on `"Smith, John"` | Use the `csv` module |
| Mixing up `dump`/`dumps` and `load`/`loads` | `TypeError` about file objects or strings | **s** = string; no **s** = file |
| Expecting tuples back from JSON | `json.loads(json.dumps((1, 2)))` is `[1, 2]` | JSON only has arrays. Convert back yourself. |
| Expecting int keys back | `{1: "a"}` round-trips as `{"1": "a"}` | JSON object keys are always strings |
| Single quotes in JSON text | `JSONDecodeError` | JSON requires double quotes: `{"a": 1}` |

---

## 🧠 Pro Corner

**CSV dialects and sniffing.** "CSV" isn't one format. Excel in some locales uses
`;`, and TSV uses tabs. `csv.reader(f, delimiter=";")` handles it, or let Python
guess:

```python
sample = file.read(2048)
dialect = csv.Sniffer().sniff(sample)
has_header = csv.Sniffer().has_header(sample)
file.seek(0)
reader = csv.reader(file, dialect)
```

`quoting=csv.QUOTE_NONNUMERIC` makes the reader convert unquoted fields to
`float`, and `QUOTE_ALL` makes the writer quote everything.

**Excel and UTF-8.** Excel on Windows assumes the legacy code page unless the file
starts with a byte-order mark. Write with `encoding="utf-8-sig"` when humans
will open the file in Excel.

**CSV injection.** A cell starting with `=`, `+`, `-` or `@` can run as a formula
when a spreadsheet opens it. If you export user-supplied data, prefix such cells
with `'`.

**JSON floats and NaN.** By default `json.dumps(float("nan"))` returns `NaN`,
which is **not valid JSON** and breaks strict parsers (JavaScript's
`JSON.parse`). Use `allow_nan=False` to fail fast. Floats are binary: `0.1 + 0.2`
serialises as `0.30000000000000004`. For money, load with
`parse_float=decimal.Decimal` and store cents as integers.

**Huge integers.** Python ints are unbounded, but JavaScript numbers lose precision
above 2**53. APIs often send big IDs as strings for this reason.

**Compact vs pretty.** `separators=(",", ":")` gives the smallest output for
network payloads. `indent=2` is for humans. `ensure_ascii=False` keeps "café"
readable instead of `"café"` (then the file must be UTF-8).

**Subclassing `JSONEncoder`.** Instead of `default=`, you can subclass
`json.JSONEncoder` and override `default(self, obj)`. Then pass `cls=MyEncoder`.
It's handy when the same rules are reused everywhere.

**Streaming large data.** `json.load` reads the whole document into memory. For
big data, use **JSON Lines** (`.jsonl`, one JSON object per line) so you can
process records one at a time. `csv.reader` is already lazy and reads row by row.

**Performance.** The stdlib `json` has a C accelerator and is fine for most
work. Third-party `orjson` / `ujson` are faster when profiling says it matters.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run `python exercises.py`.

| # | Exercise | Level |
|---|----------|-------|
| 1 | Parse a CSV string into rows | 🟢 |
| 2 | CSV rows as dictionaries | 🟢 |
| 3 | Python to pretty JSON | 🟢 |
| 4 | Read a value from JSON text | 🟢 |
| 5 | Write dictionaries as CSV text | 🟡 |
| 6 | Average a CSV column | 🟡 |
| 7 | Serialise dates and sets | 🔴 |
| 8 | JSON Lines round trip | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What's the difference between <code>json.dump</code> and <code>json.dumps</code>?</b></summary>

`dumps` returns a JSON **string**. `dump` writes JSON directly to a **file-like
object**. The same goes for `loads` (from a string) and `load` (from a file).
</details>

<details>
<summary><b>Q2. Why open CSV files with <code>newline=""</code>?</b></summary>

The csv module handles line endings itself (writing `\r\n` and correctly reading
newlines inside quoted fields). Universal-newline translation would interfere.
On Windows that produces blank rows and can corrupt multi-line fields.
</details>

<details>
<summary><b>Q3. How would you serialise a <code>datetime</code> to JSON?</b></summary>

Pass `default=` (or a `JSONEncoder` subclass) that converts it, usually with
`obj.isoformat()`. When loading, parse it back with
`datetime.fromisoformat(...)`, either manually or in an `object_hook`.
</details>

<details>
<summary><b>Q4. Is <code>json.loads(json.dumps(x)) == x</code> always true?</b></summary>

No. Tuples become lists, non-string dict keys become strings, sets and custom
objects fail without `default=`, and `NaN != NaN`. JSON is a lossy mapping of
Python's type system.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can read a CSV with `DictReader` and convert the values to numbers
- [ ] I always use `newline=""` and `encoding="utf-8"` for CSV files
- [ ] I know the difference between `dump`/`dumps` and `load`/`loads`
- [ ] I can serialise a date with `default=`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges

---

## 📚 Further reading

- [`csv` - CSV file reading and writing](https://docs.python.org/3/library/csv.html)
- [`json` - JSON encoder and decoder](https://docs.python.org/3/library/json.html)
- [RFC 8259 - The JSON format](https://datatracker.ietf.org/doc/html/rfc8259)
- [JSON Lines](https://jsonlines.org/)

---

[⬅️ Day 22](../Day-22-Exceptions/README.md) · [🏠 Course Home](../README.md) · [Day 24 ➡️](../Day-24-Dates-and-Times/README.md)
