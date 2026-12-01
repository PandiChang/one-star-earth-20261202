"""Print the one-star review of Planet Earth stored in entry.txt.

Checks the entry against the gate (1 to 159 characters, not blank) and
prints it; any problem is reported on stderr with exit status 1.
"""

import sys
from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("entry.txt")
# The review lives beside this script, so no path setup is needed.
MIN_LENGTH = 1
MAX_LENGTH = 159


def load_entry(path):
    """Return the raw text of the entry file, decoded as UTF-8."""
    return path.read_text(encoding="utf-8")


def check_not_blank(text):
    """Return an error message if the entry is empty or only whitespace."""
    if not text.strip():
        return "entry is blank"
    return None

def check_length(text):
    """Return an error message if the entry length is out of range."""
    size = len(text)
    if size < MIN_LENGTH:
        return "entry is too short: %d characters" % size
    if size > MAX_LENGTH:
        return "entry is too long: %d characters (max %d)" % (size, MAX_LENGTH)
    return None


def validate(text):
    """Run every check and return the first error found, or None."""
    for check in (check_not_blank, check_length):
        problem = check(text)
        if problem is not None:
            return problem
    return None

def main():
    """Load, validate, and print the entry; return the exit status."""
    try:
        text = load_entry(ENTRY_FILE)
    except OSError as exc:
        print("cannot read %s: %s" % (ENTRY_FILE.name, exc), file=sys.stderr)
        return 1
    problem = validate(text)
    if problem is not None:
        print("invalid entry: %s" % problem, file=sys.stderr)
        return 1
    print(text)
    return 0

if __name__ == "__main__":
    sys.exit(main())
