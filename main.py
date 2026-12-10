#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — entry program.

Writes one original one-line joke about the moment a phone dies at
1% battery as plain text to entry.txt.

The joke is a fixed string: the program is fully deterministic (the
same bytes on every run), uses only the standard library, and needs
no network, no arguments and no environment secrets.

Output location: ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when that variable
is set (used for local checks), otherwise ``/output/entry.txt``,
which is where the make.fun sandbox expects the entry.
"""

import os
import sys

JOKE = (
    "My phone died at 1% right after I sent 'tell mom I lov' "
    "\u2014 when it finally charged, her reply was just: "
    "'learn to spell first.'"
)

MAX_CHARS = 140


def main() -> int:
    joke = JOKE.strip()
    if not joke:
        print("error: joke is empty", file=sys.stderr)
        return 1
    if "\n" in joke or "\r" in joke:
        print("error: joke must be a single line", file=sys.stderr)
        return 1
    if len(joke) < 1 or len(joke) > MAX_CHARS:
        print(
            f"error: joke is {len(joke)} characters, outside the "
            f"1-{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "  " in joke:
        print("error: joke has a double space", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(joke)
    # Read the file back and confirm exactly what was written: the
    # entry must be byte-identical on every run, so a mismatch here
    # is a hard failure rather than a silent bad output.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != joke:
        print("error: read-back mismatch in entry.txt", file=sys.stderr)
        return 1
    print(f"wrote {len(joke)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
