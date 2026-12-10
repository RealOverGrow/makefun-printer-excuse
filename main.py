#!/usr/bin/env python3
"""The Printer Excuse Open -- make.fun entry.

Writes one excuse line for the moment the printer dies with a
deadline on the line, to /output/entry.txt.

Gate (competition.yaml, verbatim): /output/entry.txt must be
UTF-8 text of 1 to 160 characters, not only white space.
"""

import os

# The line. Drafted from seven candidates; the first, most obvious
# one (the LaserJet eating the bid and printing a resignation
# letter) was discarded as presumed taken, and the brief's own
# wording was avoided entirely. Exact system (the HP LaserJet in
# accounting), exact time (8:47 a.m.), absurd outcome: the payroll
# printed 47 times, once per employee, every envelope addressed
# to the CEO -- the kicker is a consequence that lands on a named
# person, in the voice of someone blurting it out at the machine.
LINE = (
    "At 8:47 a.m. the HP LaserJet in accounting printed the "
    "payroll 47 times, once per employee, and addressed every "
    "envelope to the CEO."
)


def output_path() -> str:
    """Where entry.txt goes: the sandbox mounts /output; locally we
    use output/ next to this file so the run stays self-contained."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def main() -> int:
    text = LINE.strip()
    # Gate, asserted in the program itself before anything is
    # written: 1-160 characters, UTF-8, not only white space.
    assert text, "entry must not be empty"
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 160, (
        f"entry is {len(text)} chars, gate is 1-160"
    )
    text.encode("utf-8")

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} chars")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
