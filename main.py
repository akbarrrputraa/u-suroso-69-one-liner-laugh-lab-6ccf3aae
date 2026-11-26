#!/usr/bin/env python3
"""One-Liner Laugh Lab entry.

Writes a single original, funny one-liner to /output/entry.txt:
the excuse a robot vacuum gives after eating a sock.

The line is fixed text, so the program is fully deterministic:
two runs produce byte-identical output, and it always exits 0.
Standard library only; no network, no secrets, no input.
"""

import os

# The line: deadpan, legalistic, and built from the fit itself --
# a vacuum's only defence is that the sock was, by definition, floor.
LINE = "In my defense, the sock was horizontal, unattended, and legally floor."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    """Write the one-liner to /output/entry.txt and echo it."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
