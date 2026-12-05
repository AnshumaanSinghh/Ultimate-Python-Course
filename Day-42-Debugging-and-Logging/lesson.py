"""
Day 42 - Debugging & Logging
============================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Try the debugger yourself: un-comment the breakpoint() line in section 5,
   run the file again, and type the pdb commands listed there.

NOTE: log messages go to "standard error" (stderr) - a second output stream
next to normal print() output. Your terminal shows both, mixed together.

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid
"""

import json
import logging
import logging.config
import sys
import tempfile
import traceback
from pathlib import Path

# PRO TIP: when output is piped, stdout is block-buffered but stderr isn't, so
#          prints and logs can appear out of order. Line buffering keeps them in sync.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(line_buffering=True)

# =============================================================================
# 1. THE DEBUGGING MINDSET
# =============================================================================
print("=" * 60)
print("1. The debugging mindset")
print("=" * 60)
print("1. Reproduce the bug reliably (smallest input that fails)")
print("2. Read the error message and traceback carefully")
print("3. Form a hypothesis: 'I think x is None here because...'")
print("4. Test the hypothesis: print, log, assert or use the debugger")
print("5. Fix it - then add a test so it never comes back (Day 41)")


# =============================================================================
# 2. READING A TRACEBACK
# =============================================================================
print()
print("=" * 60)
print("2. Reading a traceback")
print("=" * 60)


def load_prices():
    return {"apple": 0.5, "bread": 2.25}


def price_of(item):
    prices = load_prices()
    return prices[item]                 # KeyError if the item is missing


def basket_total(items):
    return sum(price_of(item) for item in items)


try:
    basket_total(["apple", "milk"])
except KeyError as error:
    # traceback.extract_tb() turns the traceback Python WOULD have printed into
    # a list of frames we can display compactly (file name, line, function).
    print("Traceback (most recent call last):")
    for frame in traceback.extract_tb(error.__traceback__):
        print(f"    {Path(frame.filename).name}, line {frame.lineno}, in {frame.name}:  {frame.line}")
    print(f"    {type(error).__name__}: {error}")
    # PRO TIP: traceback.format_exc() returns the full text as a string -
    #          useful for sending error reports.

# NOTE: read it BOTTOM-UP:
#   last line         -> WHAT went wrong:  KeyError: 'milk'
#   lines above it    -> WHERE: the chain of calls, most recent call LAST.
#   price_of() did the failing lookup; basket_total() called it with "milk".


# =============================================================================
# 3. PRINT DEBUGGING (DONE WELL)
# =============================================================================
print()
print("=" * 60)
print("3. Print debugging")
print("=" * 60)

items = ["apple", "bread"]
total = basket_total(items)
# The "=" inside an f-string prints the expression AND its value (3.8+).
print(f"{items=}  {total=}")
# !r shows the repr - it reveals hidden spaces, quotes and types:
user_input = "42 "
print(f"{user_input=}  {user_input!r}  {type(user_input).__name__}")
# GOTCHA: print() shows "42 " and 42 the same way. repr shows '42 ' - the trailing
#         space and quotes give away that it's a string, not a number.


# =============================================================================
# 4. assert FOR SANITY CHECKS
# =============================================================================
print()
print("=" * 60)
print("4. assert for sanity checks")
print("=" * 60)


def apply_discount(price, percent):
    # An assert documents an assumption and fails LOUDLY if it's ever false.
    assert 0 <= percent <= 100, f"percent out of range: {percent}"
    return price * (1 - percent / 100)


try:
    apply_discount(50, 150)
except AssertionError as error:
    print("AssertionError:", error)
# GOTCHA: "python -O" strips asserts. Use them for "this can't happen" checks,
#         and raise ValueError/TypeError for invalid INPUT from users.


# =============================================================================
# 5. THE DEBUGGER: breakpoint() AND pdb
# =============================================================================
print()
print("=" * 60)
print("5. The debugger (pdb)")
print("=" * 60)


def compound_interest(principal, rate, years):
    balance = principal
    for year in range(1, years + 1):
        # breakpoint()    # <- un-comment to pause HERE on every loop iteration
        balance = balance * (1 + rate)
    return round(balance, 2)


print("compound_interest(1000, 0.05, 3) =", compound_interest(1000, 0.05, 3))

# breakpoint() pauses the program and opens pdb, Python's built-in debugger.
# At the (Pdb) prompt you can inspect and control the running program:
pdb_commands = [
    ("p balance", "print a variable (pp = pretty-print)"),
    ("n", "next line (step OVER function calls)"),
    ("s", "step INTO a function call"),
    ("c", "continue until the next breakpoint"),
    ("l / ll", "list the code around the current line / whole function"),
    ("w", "where: show the call stack"),
    ("u / d", "move up / down the call stack"),
    ("b 120", "set a breakpoint on line 120"),
    ("q", "quit the debugger (and the program)"),
]
for command, meaning in pdb_commands:
    print(f"  (Pdb) {command:<10} {meaning}")
# PRO TIP: editors (VS Code, PyCharm) give you the same debugger with buttons:
#          click in the margin to set a breakpoint, then "Run > Start Debugging".
# PRO TIP: PYTHONBREAKPOINT=0 disables every breakpoint() call - handy if one
#          slips into production code.


# =============================================================================
# 6. WHY LOGGING BEATS print()
# =============================================================================
print()
print("=" * 60)
print("6. Logging basics")
print("=" * 60)

# logging gives every message a LEVEL. You choose which levels to show,
# without deleting a single line of code.
#   DEBUG     detailed info for diagnosing problems
#   INFO      confirmation that things work as expected
#   WARNING   something unexpected, but the program still works (the default level)
#   ERROR     a feature failed
#   CRITICAL  the whole program may be unable to continue
logging.basicConfig(
    level=logging.INFO,                               # show INFO and above
    format="%(levelname)-8s %(name)s: %(message)s",   # what each line looks like
    stream=sys.stderr,
    force=True,                                       # replace any earlier config
)
log = logging.getLogger("day42")       # a named logger (usually __name__)

log.debug("hidden - DEBUG is below the INFO threshold")
log.info("Shop opened")
log.warning("Only %d loaves of bread left", 2)
log.error("Payment service did not respond")
print("(The log lines above were written to stderr.)")


# =============================================================================
# 7. LOGGERS, HANDLERS AND FORMATTERS
# =============================================================================
print()
print("=" * 60)
print("7. Loggers, handlers, formatters")
print("=" * 60)

# LOGGER     - what your code calls: logger.info(...). Named, in a dotted hierarchy.
# HANDLER    - WHERE messages go: the console, a file, an email, a server...
# FORMATTER  - HOW each message looks.
# Each handler can have its own level, e.g. everything to the console but only
# warnings and worse to a file.
with tempfile.TemporaryDirectory() as temp_dir:
    log_path = Path(temp_dir) / "app.log"

    file_handler = logging.FileHandler(log_path, encoding="utf-8")
    file_handler.setLevel(logging.WARNING)                  # only WARNING+ to the file
    file_handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s",
                                                datefmt="%H:%M:%S"))
    orders = logging.getLogger("day42.orders")              # child of "day42"
    orders.addHandler(file_handler)

    orders.info("Order 17 received")                        # console only
    orders.warning("Order 17 has no delivery address")      # console AND file

    # GOTCHA (Windows): close the handler before deleting the file, or the
    #                   temporary folder can't be removed.
    orders.removeHandler(file_handler)
    file_handler.close()
    print("The log FILE contains:")
    for line in log_path.read_text(encoding="utf-8").splitlines():
        print("   ", line.split(" | ", 1)[1])               # drop the time for a stable demo

# NOTE: "day42.orders" passed its messages UP to the "day42" logger and then to
#       the root logger's console handler - that's called PROPAGATION.


# =============================================================================
# 8. LAZY FORMATTING: logger.info("x=%s", x)
# =============================================================================
print()
print("=" * 60)
print("8. Lazy %-formatting")
print("=" * 60)


class Expensive:
    """An object that counts how often it's turned into text."""
    conversions = 0

    def __str__(self):
        Expensive.conversions += 1
        return "<expensive report>"


report = Expensive()
log.debug(f"f-string: {report}")       # the f-string is built BEFORE log.debug runs...
log.debug("lazy: %s", report)          # ...but %s is only filled in if DEBUG is enabled
print("Times the object was converted to text:", Expensive.conversions)   # 1, not 2
# PRO TIP: pass arguments separately (log.info("user %s", name)). It skips work
#          for disabled levels, and log aggregators can group messages by template.


# =============================================================================
# 9. LOGGING EXCEPTIONS
# =============================================================================
print()
print("=" * 60)
print("9. Logging exceptions")
print("=" * 60)

try:
    basket_total(["caviar"])
except KeyError:
    # .exception() logs at ERROR level AND appends the full traceback.
    # Only call it inside an except block.
    log.exception("Could not price the basket")
print("(The traceback above came from log.exception().)")


# =============================================================================
# 10. CONFIGURING LOGGING WITH dictConfig
# =============================================================================
print()
print("=" * 60)
print("10. dictConfig")
print("=" * 60)

# Real apps configure logging ONCE, at start-up, often from a dict (or a JSON /
# YAML file loaded into a dict).
LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "short": {"format": "[%(levelname)s] %(name)s - %(message)s"},
    },
    "handlers": {
        "console": {"class": "logging.StreamHandler", "formatter": "short",
                    "stream": "ext://sys.stderr", "level": "DEBUG"},
    },
    "loggers": {
        "day42.payments": {"level": "DEBUG", "handlers": ["console"], "propagate": False},
    },
}
logging.config.dictConfig(LOGGING_CONFIG)
payments = logging.getLogger("day42.payments")
payments.debug("Connecting to the payment provider")   # DEBUG is enabled for this logger
payments.info("Charged $12.50")
print("(Two lines above were formatted by the dictConfig 'short' formatter.)")


# =============================================================================
# 11. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("11. Pro corner")
print("=" * 60)


# PRO TIP: STRUCTURED logging - one JSON object per line - lets tools like
#          Elasticsearch, Loki or Datadog search and filter by field.
class JsonFormatter(logging.Formatter):
    def format(self, record):
        data = {"level": record.levelname, "logger": record.name, "message": record.getMessage()}
        if hasattr(record, "order_id"):          # fields passed via extra={...}
            data["order_id"] = record.order_id
        return json.dumps(data)


structured = logging.getLogger("day42.structured")
structured.propagate = False
json_handler = logging.StreamHandler(sys.stderr)
json_handler.setFormatter(JsonFormatter())
structured.addHandler(json_handler)
structured.warning("Payment retried", extra={"order_id": 17})

# PRO TIP: the formatter is just a function of a LogRecord - easy to unit test:
record = logging.LogRecord("demo", logging.INFO, __file__, 1, "hello %s", ("world",), None)
print("JsonFormatter output:", JsonFormatter().format(record))

# PRO TIP: LoggerAdapter adds the same context to every message from a component.
request_log = logging.LoggerAdapter(payments, {"request_id": "abc123"})
request_log.info("Refund issued")          # same logger, context available on the record

# PRO TIP: more tools for hard bugs:
#   python -X dev script.py     extra runtime checks and warnings (dev mode)
#   import faulthandler; faulthandler.enable()   tracebacks even on hard crashes
#   python -m pdb script.py     run under the debugger; it stops AT a crash
#                               so you can inspect variables ("post-mortem")
#   import pdb; pdb.pm()        post-mortem of the last crash, from the REPL
#   logging.handlers.RotatingFileHandler   log files that don't grow forever
print("Library rule: never call basicConfig() in a LIBRARY - only applications configure logging.")


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Read tracebacks bottom-up; reproduce, hypothesise, test, fix")
print("- f'{x=}' and !r make print debugging clearer; breakpoint() opens pdb")
print("- logging levels: DEBUG < INFO < WARNING < ERROR < CRITICAL")
print("- Loggers (what), handlers (where), formatters (how); configure once")
print("- Use lazy %s arguments and logger.exception() inside except blocks")
print("\nNext up: Day 43 - Clean Code & PEP 8!")
