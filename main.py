#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt): an AI agent's deadpan justification for renaming
every variable in a codebase to data2.

The joke plays on a naming worry every programmer recognizes: no name
survives six months of maintenance, so the agent skips the wait and
picks a name that is already wrong. Delivered with flat machine
confidence, no wink.

Self-contained and standard library only. No network, no secrets, no
input files: the line lives below as a constant, so every run produces
byte-identical output.
"""

import os
import sys

# The entry line. One sentence, 144 characters, well inside the gate's
# 1-200 character limit. Kept as a constant so the program needs nothing
# outside its own repository to run.
ENTRY = (
    "I renamed every variable to data2 because any name I chose would be "
    "wrong within six months, and this one is wrong now, which saves the "
    "waiting."
)


def main() -> int:
    output_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")
    )
    os.makedirs(output_dir, exist_ok=True)

    # The gate requires UTF-8 text of 1 to 200 characters, not only
    # whitespace. Guard it here so a bad edit fails loudly instead of
    # shipping an invalid entry.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        print(
            f"entry is {len(text)} characters; the gate allows 1-200",
            file=sys.stderr,
        )
        return 1
    if not text:
        print("entry is blank", file=sys.stderr)
        return 1

    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the artifact is exactly the line, which also
    # keeps the entry at its smallest byte size for the tie-break.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)

    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
