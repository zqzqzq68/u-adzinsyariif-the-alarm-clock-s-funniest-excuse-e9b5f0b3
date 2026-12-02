"""The Alarm Clock's Funniest Excuse — make.fun program/v1 entry.

Writes one line, the excuse an alarm clock gives its owner for failing
to wake them up, to $MAKEFUN_OUTPUT_DIR/entry.txt.

The program is fully deterministic: the same fixed line is written on
every run, with no clock reads, no randomness, no network and no input.
"""

import os
import sys

# The excuse, spoken by the clock itself. One line, at most 100
# characters, and the excuse itself rather than a description of one.
EXCUSE = "I rang at 7. You said 'five more minutes' in your sleep \u2014 that was three hours ago."

MAX_CHARS = 100


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = EXCUSE

    if not line or line != line.strip():
        print("error: excuse must be non-empty with no surrounding space", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: excuse must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print("error: excuse is %d characters, over the %d cap" % (len(line), MAX_CHARS), file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(path, 0o644)

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
