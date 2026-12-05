"""
Day 20 - Project: Contact Book (reference solution)
===================================================

A menu-driven contact manager built ONLY with what you've learned so far:
variables, strings, conditionals, loops, lists, dicts, functions and modules.

Run it
------
    python solution.py           # the real, interactive app
    python solution.py --demo    # a scripted demo (no typing needed)

How the code is organised (read it in this order)
-------------------------------------------------
1. Constants            - settings in one place
2. Validation           - small functions that check user input
3. Core logic           - add / search / update / delete / format (NO input/print)
4. Saving and loading   - bonus feature (a preview of Days 21-23)
5. The menu (UI)        - the only part that talks to the user
6. Demo + entry point

PRO TIP: keeping the "core logic" free of input() and print() is the most
important design decision here. Those functions are easy to test, reuse in a
GUI or web app, and reason about. The UI layer is thin glue on top.
"""

import json
import sys
import tempfile
from pathlib import Path

# =============================================================================
# 1. CONSTANTS
# =============================================================================
MENU = """
============ CONTACT BOOK ============
 1. Add a contact
 2. List all contacts
 3. Search contacts
 4. Update a contact
 5. Delete a contact
 6. Save to file
 7. Load from file
 0. Quit
======================================"""

DEFAULT_FILE = "contacts.json"
MAX_NAME_LENGTH = 40
MIN_PHONE_DIGITS = 7
MAX_PHONE_DIGITS = 15          # the international (E.164) maximum
ALLOWED_PHONE_CHARS = "0123456789 +-()"


# =============================================================================
# 2. VALIDATION
# Each function returns None when the value is OK, or an error message string.
# That makes the calling code read naturally:
#     error = phone_error(phone)
#     if error:
#         print(error)
# =============================================================================
def clean_text(text):
    """Trim the ends and collapse repeated spaces: '  Ana   Silva ' -> 'Ana Silva'."""
    return " ".join(text.split())


def name_error(name):
    """Return an error message for an invalid name, else None."""
    if not name:
        return "Name cannot be empty."
    if len(name) > MAX_NAME_LENGTH:
        return f"Name must be at most {MAX_NAME_LENGTH} characters."
    return None


def phone_error(phone):
    """Return an error message for an invalid phone number, else None."""
    if not phone:
        return "Phone number cannot be empty."
    for ch in phone:
        if ch not in ALLOWED_PHONE_CHARS:
            return f"Phone numbers may only contain digits, spaces and + - ( ). Found {ch!r}."
    digit_count = sum(1 for ch in phone if ch.isdigit())
    if digit_count < MIN_PHONE_DIGITS:
        return f"Phone number needs at least {MIN_PHONE_DIGITS} digits."
    if digit_count > MAX_PHONE_DIGITS:
        return f"Phone number can have at most {MAX_PHONE_DIGITS} digits."
    return None


def email_error(email):
    """Return an error message for an invalid email, else None. Empty is allowed."""
    if email == "":
        return None                           # email is optional
    if " " in email or email.count("@") != 1:
        return "Email must contain exactly one @ and no spaces."
    local_part, domain = email.split("@")
    if not local_part:
        return "Email needs something before the @."
    if "." not in domain or domain.startswith(".") or domain.endswith("."):
        return "Email domain must look like example.com."
    return None
    # PRO TIP: real email validation is notoriously complex (see RFC 5322).
    # In production, check the basic shape, then send a confirmation email.


# =============================================================================
# 3. CORE LOGIC - pure functions on a list of contact dicts
# A contact looks like: {"name": "Ana Silva", "phone": "+1 555-0101", "email": ""}
# =============================================================================
def find_index(contacts, name):
    """Return the position of the contact with this name (any case), or -1."""
    wanted = clean_text(name).lower()
    for index, contact in enumerate(contacts):
        if contact["name"].lower() == wanted:
            return index
    return -1


def add_contact(contacts, name, phone, email=""):
    """Validate and add a contact. Return (success, message)."""
    # Emails are stored lowercase so "Ana@Example.com" and "ana@example.com"
    # count as the same address (true for virtually every real mail server).
    name, phone, email = clean_text(name), clean_text(phone), email.strip().lower()
    for error in (name_error(name), phone_error(phone), email_error(email)):
        if error:
            return False, error
    if find_index(contacts, name) != -1:
        return False, f"A contact named {name!r} already exists."
    contacts.append({"name": name, "phone": phone, "email": email})
    return True, f"Added {name}."


def search_contacts(contacts, query):
    """Return contacts whose name, phone or email contains query (any case)."""
    query = clean_text(query).lower()
    if not query:
        return []
    matches = []
    for contact in contacts:
        haystack = " ".join([contact["name"], contact["phone"], contact["email"]]).lower()
        if query in haystack:
            matches.append(contact)
    return matches


def update_contact(contacts, name, phone=None, email=None):
    """Change the phone and/or email of an existing contact.
    Pass None (or leave out) a field to keep its current value.
    Return (success, message)."""
    index = find_index(contacts, name)
    if index == -1:
        return False, f"No contact named {clean_text(name)!r}."
    contact = contacts[index]
    if phone is not None:
        phone = clean_text(phone)
        error = phone_error(phone)
        if error:
            return False, error
    if email is not None:
        email = email.strip().lower()
        error = email_error(email)
        if error:
            return False, error
    # Only change things after EVERY check passed, so a half-valid update
    # never leaves the contact in a mixed state.
    if phone is not None:
        contact["phone"] = phone
    if email is not None:
        contact["email"] = email
    return True, f"Updated {contact['name']}."


def delete_contact(contacts, name):
    """Remove a contact by name. Return (success, message)."""
    index = find_index(contacts, name)
    if index == -1:
        return False, f"No contact named {clean_text(name)!r}."
    removed = contacts.pop(index)
    return True, f"Deleted {removed['name']}."


def format_contacts(contacts):
    """Return a neat table of contacts sorted by name, as one string."""
    if not contacts:
        return "No contacts to show."
    ordered = sorted(contacts, key=lambda c: c["name"].lower())
    lines = [
        f"{'#':>2}  {'Name':<20} {'Phone':<16} Email",
        f"{'--':>2}  {'-' * 20} {'-' * 16} {'-' * 24}",
    ]
    for number, contact in enumerate(ordered, start=1):
        email = contact["email"] or "-"
        lines.append(f"{number:>2}  {contact['name']:<20} {contact['phone']:<16} {email}")
    lines.append(f"({len(contacts)} contact{'s' if len(contacts) != 1 else ''})")
    return "\n".join(lines)


# =============================================================================
# 4. SAVING AND LOADING (bonus - files and JSON are covered on Days 21-23)
# =============================================================================
def save_contacts(contacts, path):
    """Write contacts to a JSON file. Return (success, message)."""
    path = Path(path)
    try:
        text = json.dumps(contacts, indent=2, ensure_ascii=False)
        path.write_text(text, encoding="utf-8")
    except OSError as error:                 # e.g. folder missing, no permission
        return False, f"Could not save: {error}"
    return True, f"Saved {len(contacts)} contact(s) to {path.name}."


def load_contacts(path):
    """Read contacts from a JSON file. Return (contacts_or_None, message)."""
    path = Path(path)
    if not path.exists():
        return None, f"No file called {path.name}."
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        return None, f"Could not read {path.name}: {error}"
    # Never trust file contents blindly - check the shape of every record.
    loaded = []
    for item in data if isinstance(data, list) else []:
        if isinstance(item, dict) and isinstance(item.get("name"), str) and isinstance(item.get("phone"), str):
            add_contact(loaded, item["name"], item["phone"], str(item.get("email", "")))
    return loaded, f"Loaded {len(loaded)} contact(s) from {path.name}."


# =============================================================================
# 5. THE MENU - the only code that uses input() and print()
# `ask` is the function used to read input. It's normally the built-in
# input(), but the demo passes in a scripted version instead.
# =============================================================================
def ask_until_valid(ask, prompt, check):
    """Keep asking until check(answer) returns None (no error)."""
    while True:
        answer = clean_text(ask(prompt))
        error = check(answer)
        if error is None:
            return answer
        print("  ! " + error)


def handle_add(contacts, ask):
    name = ask_until_valid(ask, "Name: ", name_error)
    if find_index(contacts, name) != -1:
        print(f"  ! A contact named {name!r} already exists. Use 'Update' instead.")
        return
    phone = ask_until_valid(ask, "Phone: ", phone_error)
    email = ask_until_valid(ask, "Email (optional, press Enter to skip): ", email_error)
    ok, message = add_contact(contacts, name, phone, email)
    print(("  + " if ok else "  ! ") + message)


def handle_search(contacts, ask):
    query = ask("Search for (part of a name, phone or email): ")
    matches = search_contacts(contacts, query)
    if matches:
        print(format_contacts(matches))
    else:
        print("  No matches.")


def handle_update(contacts, ask):
    name = ask("Name of the contact to update: ")
    index = find_index(contacts, name)
    if index == -1:
        print(f"  ! No contact named {clean_text(name)!r}.")
        return
    contact = contacts[index]
    print("  Leave blank to keep the current value.")
    new_phone = ask(f"New phone [{contact['phone']}]: ").strip()
    new_email = ask(f"New email [{contact['email'] or '-'}]: ").strip()
    ok, message = update_contact(
        contacts,
        name,
        phone=new_phone or None,         # blank -> None -> keep current value
        email=new_email or None,
    )
    print(("  * " if ok else "  ! ") + message)


def handle_delete(contacts, ask):
    name = ask("Name of the contact to delete: ")
    index = find_index(contacts, name)
    if index == -1:
        print(f"  ! No contact named {clean_text(name)!r}.")
        return
    real_name = contacts[index]["name"]
    if ask(f"Really delete {real_name}? (y/n): ").strip().lower() == "y":
        ok, message = delete_contact(contacts, real_name)
        print("  - " + message)
    else:
        print("  Cancelled.")


def handle_save(contacts, ask, default_path):
    # The prompt shows just the file name; pressing Enter uses the full default path.
    path = ask(f"File to save to [{Path(default_path).name}]: ").strip() or str(default_path)
    ok, message = save_contacts(contacts, path)
    print(("  > " if ok else "  ! ") + message)


def handle_load(contacts, ask, default_path):
    path = ask(f"File to load from [{Path(default_path).name}]: ").strip() or str(default_path)
    loaded, message = load_contacts(path)
    if loaded is None:
        print("  ! " + message)
        return
    contacts.clear()                    # replace the current list IN PLACE
    contacts.extend(loaded)
    print("  < " + message)


def main(ask=input, default_path=DEFAULT_FILE):
    """Run the menu loop until the user chooses 0 (or input runs out)."""
    contacts = []
    print("Welcome to your Contact Book!")
    while True:
        print(MENU)
        try:
            choice = ask("Choose an option: ").strip()
        except (EOFError, KeyboardInterrupt):   # Ctrl+D / Ctrl+C / no more input
            print("\nGoodbye!")
            return contacts
        if choice == "1":
            handle_add(contacts, ask)
        elif choice == "2":
            print(format_contacts(contacts))
        elif choice == "3":
            handle_search(contacts, ask)
        elif choice == "4":
            handle_update(contacts, ask)
        elif choice == "5":
            handle_delete(contacts, ask)
        elif choice == "6":
            handle_save(contacts, ask, default_path)
        elif choice == "7":
            handle_load(contacts, ask, default_path)
        elif choice == "0":
            print("Goodbye!")
            return contacts
        else:
            print(f"  ! {choice!r} is not an option. Please type a number from the menu.")


# =============================================================================
# 6. DEMO + ENTRY POINT
# =============================================================================
def make_scripted_ask(answers):
    """Return an ask(prompt) function that 'types' the given answers.

    It prints each prompt with its answer, so the output reads exactly like
    a real session. (This is a closure from Day 16!)
    """
    remaining = list(answers)

    def scripted_ask(prompt):
        if not remaining:
            raise EOFError          # behave like input() at the end of input
        answer = remaining.pop(0)
        print(prompt + answer)
        return answer

    return scripted_ask


def run_demo():
    """Drive the REAL menu with scripted answers - no keyboard needed."""
    with tempfile.TemporaryDirectory() as folder:      # deleted automatically
        save_path = str(Path(folder) / "demo_contacts.json")
        answers = [
            "1", "  Ana   Silva ", "+1 555-0101", "Ana@Example.com",   # messy input gets cleaned
            "1", "Ben Okafor", "020 7946 0958", "",                   # no email
            "1", "ana silva",                                         # duplicate name
            "1", "Cy Tan", "12ab", "555 0199", "cy@mail", "cy@mail.com",  # fix bad input
            "2",
            "3", "ben",
            "4", "Ana Silva", "", "ana.silva@example.com",            # keep phone, new email
            "5", "Ben Okafor", "y",
            "6", "",                                                  # Enter = default file
            "5", "Cy Tan", "n",                                       # cancelled delete
            "7", "",
            "2",
            "9",                                                      # invalid menu option
            "0",
        ]
        final = main(ask=make_scripted_ask(answers), default_path=save_path)
    print(f"\nDemo finished with {len(final)} contacts. Run without --demo to try it yourself!")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        run_demo()
    else:
        main()
