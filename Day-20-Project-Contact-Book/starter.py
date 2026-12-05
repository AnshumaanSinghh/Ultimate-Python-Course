"""
Day 20 - Project: Contact Book (STARTER)
========================================

This is YOUR file. Build the contact book here, step by step, following the
build plan in README.md.

    python starter.py           # run your app
    python starter.py --demo    # check your progress: which functions work yet?

The structure is already laid out for you:

1. Validation   - name_error(), phone_error(), email_error()
2. Core logic   - find_index(), add_contact(), search_contacts(),
                  update_contact(), delete_contact(), format_contacts()
3. The menu     - main() (the loop is started for you - finish the options)

Rule of thumb: core logic functions RETURN values and never call input()
or print(). Only the menu talks to the user. This keeps every function easy
to test - and lets `--demo` check them automatically.

A contact is a dict like:
    {"name": "Ana Silva", "phone": "+1 555-0101", "email": "ana@example.com"}
and the contact book is a list of those dicts.
"""

import sys

MENU = """
============ CONTACT BOOK ============
 1. Add a contact
 2. List all contacts
 3. Search contacts
 4. Update a contact
 5. Delete a contact
 0. Quit
======================================"""

MAX_NAME_LENGTH = 40
MIN_PHONE_DIGITS = 7


# =============================================================================
# 1. VALIDATION - return None if the value is OK, otherwise an error message
# =============================================================================
def clean_text(text):
    """Trim the ends and collapse repeated spaces. (Done for you!)

    >>> clean_text("  Ana   Silva ")
    'Ana Silva'
    """
    return " ".join(text.split())


def name_error(name):
    """Return None if the name is valid, else an error message string.
    Invalid: empty, or longer than MAX_NAME_LENGTH characters.

    >>> name_error("Ana") is None
    True
    >>> name_error("")
    'Name cannot be empty.'
    """
    pass  # TODO (Step 1): write your code here


def phone_error(phone):
    """Return None if the phone number is valid, else an error message.
    Valid: only digits, spaces and + - ( ) characters, and at least
    MIN_PHONE_DIGITS digits in total.

    >>> phone_error("+1 555-0101") is None
    True
    >>> phone_error("12ab") is None
    False
    """
    pass  # TODO (Step 1): write your code here


def email_error(email):
    """Return None if the email is valid OR empty (email is optional),
    else an error message. Valid: exactly one @, no spaces, something before
    the @, and a dot somewhere in the part after the @.

    >>> email_error("") is None
    True
    >>> email_error("cy@mail") is None
    False
    """
    pass  # TODO (Step 1): write your code here


# =============================================================================
# 2. CORE LOGIC - work on the list of contacts; no input() or print() here!
# =============================================================================
def find_index(contacts, name):
    """Return the index of the contact whose name matches (ignoring case
    and extra spaces), or -1 if there isn't one."""
    pass  # TODO (Step 2): write your code here


def add_contact(contacts, name, phone, email=""):
    """Clean and validate the values, refuse duplicate names, then append a
    new contact dict. Return a tuple (success, message), e.g.
    (True, "Added Ana Silva.") or (False, "Name cannot be empty.")."""
    pass  # TODO (Step 2): write your code here


def search_contacts(contacts, query):
    """Return a list of contacts whose name, phone or email CONTAINS the
    query, ignoring case. An empty query returns []."""
    pass  # TODO (Step 3): write your code here


def update_contact(contacts, name, phone=None, email=None):
    """Change the phone and/or email of the named contact. A value of None
    means "keep the current value". Validate new values first.
    Return (success, message)."""
    pass  # TODO (Step 3): write your code here


def delete_contact(contacts, name):
    """Remove the named contact. Return (success, message)."""
    pass  # TODO (Step 3): write your code here


def format_contacts(contacts):
    """Return ONE string: a table of the contacts sorted by name, or
    "No contacts to show." when the list is empty. Example:

     #  Name                 Phone            Email
    --  -------------------- ---------------- ------------------------
     1  Ana Silva            +1 555-0101      ana@example.com
     2  Ben Okafor           020 7946 0958    -
    """
    pass  # TODO (Step 4): write your code here


# =============================================================================
# 3. THE MENU - the only place that uses input() and print()
# =============================================================================
def main():
    contacts = []
    print("Welcome to your Contact Book!")
    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()
        if choice == "1":
            # TODO (Step 5): ask for name, phone and email with input(),
            #                call add_contact(), and print its message.
            print("TODO: adding contacts isn't built yet.")
        elif choice == "2":
            print(format_contacts(contacts))
        elif choice == "3":
            print("TODO: searching isn't built yet.")       # TODO (Step 5)
        elif choice == "4":
            print("TODO: updating isn't built yet.")        # TODO (Step 5)
        elif choice == "5":
            print("TODO: deleting isn't built yet.")        # TODO (Step 5)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print(f"{choice!r} is not an option.")


# =============================================================================
# PROGRESS CHECK - `python starter.py --demo` calls each function with sample
# data and tells you which ones are done. (No need to edit this part.)
# =============================================================================
def _progress_report():
    print("Contact Book - progress check")
    print("-" * 50)
    sample = []
    checks = [
        ("name_error", lambda: name_error("") is not None and name_error("Ana") is None),
        ("phone_error", lambda: phone_error("12ab") is not None and phone_error("+1 555-0101") is None),
        ("email_error", lambda: email_error("cy@mail") is not None and email_error("") is None),
        ("add_contact", lambda: add_contact(sample, " Ana  Silva ", "+1 555-0101", "ana@example.com")[0]
            and add_contact(sample, "Ben Okafor", "020 7946 0958")[0]
            and not add_contact(sample, "ana silva", "5550000000")[0]),
        ("find_index", lambda: find_index(sample, "BEN OKAFOR") == 1 and find_index(sample, "Zed") == -1),
        ("search_contacts", lambda: len(search_contacts(sample, "okaf")) == 1),
        ("update_contact", lambda: update_contact(sample, "Ana Silva", email="a@b.com")[0]
            and sample[0]["email"] == "a@b.com" and sample[0]["phone"] == "+1 555-0101"),
        ("format_contacts", lambda: "Ana Silva" in format_contacts(sample)
            and format_contacts([]) == "No contacts to show."),
        ("delete_contact", lambda: delete_contact(sample, "Ben Okafor")[0] and len(sample) == 1),
    ]
    done = 0
    for name, check in checks:
        try:
            ok = bool(check())
        except Exception as error:     # unfinished stubs return None, which breaks the checks
            ok = False
            if "NoneType" in str(error):
                reason = "not written yet - it returns None"
            else:
                reason = f"{type(error).__name__}: {error}"
        else:
            reason = "not written yet, or returns an unexpected result"
        if ok:
            done += 1
            print(f"  OK    {name}()")
        else:
            print(f"  TODO  {name}()  ({reason})")
    print("-" * 50)
    print(f"{done}/{len(checks)} functions working.")
    if done == len(checks):
        print("Core logic complete! Now finish the menu in main() (Step 5).")
    else:
        print("Keep going - follow the build plan in README.md.")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        _progress_report()
    else:
        main()
