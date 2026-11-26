#!/usr/bin/env python3
"""One-Liner Laughs (u-coral-404-one-liner-laughs-aa872d41) — program v2.

Writes exactly one joke, one line, 1-200 characters, to entry.txt
inside $MAKEFUN_OUTPUT_DIR (fallback /output).

Standard library only, no network, no randomness, no clock reads:
every run writes byte-identical output.

Angle: autocorrect (fresh angle — the saturated password-manager /
GPS / smart-fridge / calendar / cloud / to-do-list / bug-report
angles are deliberately avoided). Setup promises a mundane work
email; the payoff lands somewhere nobody expected.

Revision v1 -> v2 (genuine punchline edit, not a comment tweak):
- "turned ... into" -> "changed ... to" (snappier verb, 2 words cut).
- Payoff reordered so the absurd authority lands FIRST: NASA confirms
  before HR even answers — surprise up front, deadpan silence as kicker.
- "hasn't replied, but NASA has" -> "NASA confirmed, HR still hasn't
  replied" — "still" adds the waiting-forever sting; the "but" that
  softened the punch is gone.
"""

import hashlib
import os
import sys

ENTRY = (
    "My autocorrect changed 'meeting at noon' to 'meeting at the moon' "
    "\u2014 NASA confirmed, HR still hasn't replied."
)

OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
OUTPUT_DIR_FALLBACK = "/output"
OUTPUT_NAME = "entry.txt"


def validate(entry=ENTRY):
    """Check the entry against the competition rules.

    Returns (True, []) when the entry is valid, otherwise
    (False, [reasons...]).
    """
    errors = []
    if not isinstance(entry, str):
        return False, ["entry is not a string"]
    if entry != entry.strip():
        errors.append("entry has leading or trailing whitespace")
    if not entry.strip():
        errors.append("entry is empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        errors.append("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        errors.append("entry must be 1-200 characters, got %d" % len(entry))
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError:
        errors.append("entry is not valid UTF-8")
    return (not errors), errors


def main():
    ok, errors = validate()
    if not ok:
        print("invalid entry: %s" % "; ".join(errors), file=sys.stderr)
        return 1
    output_dir = os.environ.get(OUTPUT_DIR_ENV, OUTPUT_DIR_FALLBACK)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_NAME)
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%d chars, sha256 %s)" % (path, len(ENTRY), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
