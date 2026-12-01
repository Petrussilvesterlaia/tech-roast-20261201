"""One-Line Tech Roast — make.fun entry.

Writes a single roast line to /output/entry.txt and validates it
against the competition gate: UTF-8 text, 1-160 characters, not
only whitespace.
"""

import os
import sys

MAX_LENGTH = 160
OUTPUT_PATH = "/output/entry.txt"

ENTRY = "My phone's AI finishes my sentences before I do \u2014 and somehow still gets them wrong."


def validate(text):
    """Check the entry against the gate; return an error string or None."""
    if not isinstance(text, str):
        return "entry is not text"
    if len(text) < 1:
        return "entry is empty"
    if len(text) > MAX_LENGTH:
        return "entry is %d characters, over the %d limit" % (len(text), MAX_LENGTH)
    if text.strip() == "":
        return "entry is only whitespace"
    for ch in text:
        if ord(ch) < 0x20 and ch not in ("\n", "\t"):
            return "entry contains a control character U+%04X" % ord(ch)
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
