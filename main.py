"""Write the excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. The grader runs this with python3.13 in a read-only,
network-free sandbox, so the program does nothing but write one short
UTF-8 text file.
"""

import os
import sys

EXCUSE = (
    "Okay, in my defense, the backup was inside the database "
    "I just deleted \u2014 for safekeeping."
)


def main():
    # Gate: the entry must be 1-140 characters of non-blank UTF-8 text.
    if not (1 <= len(EXCUSE) <= 140 and EXCUSE.strip()):
        raise SystemExit("entry line fails the 1-140 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write with no trailing newline: the gate counts every character,
    # and the judge reads the line exactly as written.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
