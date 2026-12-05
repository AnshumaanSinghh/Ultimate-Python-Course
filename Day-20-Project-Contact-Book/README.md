# Day 20 - 🛠️ Project: Contact Book

> **Phase 2 - Data Structures & Functions** · ⏱️ ~2-3 hours · Level: 🟡 Intermediate

[⬅️ Day 19 - Modules & Packages](../Day-19-Modules-and-Packages/README.md) · [🏠 Course Home](../README.md) · [Day 21 - File Handling ➡️](../Day-21-File-Handling/README.md)

---

## 🎯 The goal

Build a **menu-driven contact manager** that runs in the terminal. It's your first
complete program, and it brings together everything from Days 1-19: strings,
conditionals, loops, lists, dicts, functions, closures and modules.

```
============ CONTACT BOOK ============
 1. Add a contact
 2. List all contacts
 3. Search contacts
 4. Update a contact
 5. Delete a contact
 0. Quit
======================================
Choose an option: 2
 #  Name                 Phone            Email
--  -------------------- ---------------- ------------------------
 1  Ana Silva            +1 555-0101      ana@example.com
 2  Ben Okafor           020 7946 0958    -
(2 contacts)
```

| File | What it is |
|------|------------|
| [`starter.py`](starter.py) | **Your workspace.** The structure and function stubs are ready. Fill them in. |
| [`solution.py`](solution.py) | A complete, commented reference solution (plus save/load as a bonus). |

```bash
python starter.py --demo     # progress check: which of your functions work yet?
python starter.py            # run your app
python solution.py --demo    # watch the finished app run a scripted session
python solution.py           # play with the finished app
```

---

## 📋 Requirements

Your contact book must:

1. **Add** a contact with a name, a phone number and an optional email
2. **List** all contacts in a neat table, sorted by name (ignoring case)
3. **Search** contacts by any part of their name, phone or email (ignoring case)
4. **Update** a contact's phone and/or email (blank input keeps the old value)
5. **Delete** a contact, after asking "are you sure?"
6. **Validate** input and explain problems clearly. Never crash on bad input:
   - names can't be empty or longer than 40 characters
   - phone numbers may contain only digits, spaces and `+ - ( )`, with at least 7 digits
   - emails are optional, but if given need exactly one `@` and a dot in the domain
   - no two contacts may have the same name (ignoring case)
7. **Clean** input: `"  Ana   Silva "` is stored as `"Ana Silva"`
8. Keep running until the user chooses **0. Quit**

---

## 🧱 Design: separate logic from the user interface

The most important idea in this project is splitting the code into two layers:

```
 +-----------------------------+        +-------------------------------+
 |  MENU (user interface)      |        |  CORE LOGIC                   |
 |  input() and print() only   | -----> |  add_contact, search_contacts |
 |  main(), handle_add(), ...  | <----- |  update, delete, format...    |
 +-----------------------------+        |  NO input(), NO print()       |
                                        +-------------------------------+
```

Core functions take data in and **return** results, for example
`add_contact(contacts, name, phone, email)` returns `(True, "Added Ana Silva.")` or
`(False, "Name cannot be empty.")`. The menu decides how to show them. Benefits:

- Each core function can be checked automatically (that's how `--demo` grades you)
- You could swap the terminal menu for a GUI or website without touching the logic
- Bugs are easier to find because each function does one job

**Data model:** the contact book is a **list of dicts**:

```python
contacts = [
    {"name": "Ana Silva", "phone": "+1 555-0101", "email": "ana@example.com"},
    {"name": "Ben Okafor", "phone": "020 7946 0958", "email": ""},
]
```

---

## 🪜 Step-by-step build plan

Run `python starter.py --demo` after every step to watch your progress.

**Step 1: Validation (`name_error`, `phone_error`, `email_error`)**
Each returns `None` when the value is fine, or an error message string.
*Hint:* loop over the characters of the phone number and check each one is in
`"0123456789 +-()"`. Count digits with `ch.isdigit()`.

**Step 2: `find_index` and `add_contact`**
`find_index` loops with `enumerate()` and compares names with `.lower()`.
`add_contact` cleans the inputs with `clean_text`, runs the three validators, checks
for duplicates with `find_index`, then appends a new dict and returns `(True, message)`.

**Step 3: `search_contacts`, `update_contact`, `delete_contact`**
For search, join the three fields into one lowercase string and use `in`.
For update, validate **everything first** and only then change the dict, so a bad
email doesn't leave a half-updated contact. For delete, use `list.pop(index)`.

**Step 4: `format_contacts`**
Sort with `sorted(contacts, key=lambda c: c["name"].lower())`, number the rows with
`enumerate(..., start=1)`, and align columns with f-string padding like
`f"{name:<20}"` (Day 5). Build a list of lines and return `"\n".join(lines)`.

**Step 5: The menu**
Finish `main()`: for each option, ask for input with `input()`, call your core
function, and print the message it returns. A helper that keeps asking until the
answer is valid saves a lot of repetition:

```python
def ask_until_valid(prompt, check):
    while True:
        answer = clean_text(input(prompt))
        error = check(answer)
        if error is None:
            return answer
        print("  ! " + error)
```

**Step 6: Polish**
Confirm before deleting, show a friendly message for unknown menu options, and say
goodbye when quitting. Then compare your code with `solution.py`.

---

## 💡 Hints

<details>
<summary>How do I return two values?</summary>

Return a tuple: `return True, f"Added {name}."`. The caller unpacks it:
`ok, message = add_contact(...)`.
</details>

<details>
<summary>My search finds nothing!</summary>

Lowercase **both** sides: `query.lower() in contact["name"].lower()`.
</details>

<details>
<summary>How do I keep the old value when the user presses Enter?</summary>

`input()` returns `""` for a blank line, and an empty string is falsy, so
`new_phone or None` turns blank input into `None` ("keep the current value").
</details>

<details>
<summary>How does the solution's demo "type" answers without a keyboard?</summary>

`main()` takes an `ask` parameter that defaults to the built-in `input`. The demo
passes a closure that returns scripted answers instead. This is called
**dependency injection**, and it's a great trick for testing interactive programs.
</details>

---

## 🧠 Stretch goals (for pros)

1. **Persistence:** save to and load from JSON (the solution includes this as a bonus).
   Write atomically: save to a temporary file, then `os.replace()` it over the real one
   so a crash can't corrupt your data.
2. **Refactor to a `@dataclass Contact`** (Day 37) and a `ContactBook` class (Day 31).
   Make `ContactBook` iterable and give it `__len__` and `__contains__` (Day 35).
3. **Fuzzy search:** use `difflib.get_close_matches` so `"Ana Slva"` still finds
   `"Ana Silva"`, and rank results by similarity.
4. **Multiple phone numbers** per contact with labels (`{"mobile": ..., "work": ...}`).
5. **Tests:** write `unittest` tests for every core function (Day 41). Because the
   logic is separate from the UI, this needs no mocking at all.
6. **Import/export CSV** with the `csv` module (Day 23), so contacts open in a spreadsheet.
7. **A real CLI** with `argparse` subcommands: `python contacts.py add "Ana" 555...` (Day 48).
8. **SQLite storage** with an indexed name column (Day 47).

---

## ✅ Checklist

- [ ] `python starter.py --demo` shows all functions working
- [ ] Every menu option works, and bad input never crashes the program
- [ ] Core functions don't call `input()` or `print()`
- [ ] I compared my solution with `solution.py` and noted at least two differences
- [ ] (Pro) I completed at least two stretch goals

---

[⬅️ Day 19](../Day-19-Modules-and-Packages/README.md) · [🏠 Course Home](../README.md) · [Day 21 ➡️](../Day-21-File-Handling/README.md)
