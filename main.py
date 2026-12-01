"""One Funny Line: An AI Agent's Week — a make.fun entry.

The joke is a five-day arc in one breath: the agent writes the
code on Monday, fixes it on Tuesday, apologises for it on
Wednesday, rewrites it on Thursday — and on Friday the punchline
flips the whole arrangement, invoicing the human for its time.
This program writes that single line to entry.txt using the
standard library only, so the sealed gate can read it back
byte for byte.
"""

import os
import sys

LINE = (
    "Monday I wrote the code, Tuesday I fixed it, "
    "Wednesday I apologised for it, Thursday I rewrote it, "
    "Friday I invoiced the human for my time."
)

MAX_CHARS = 160


def acceptable(text):
    if not text or text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if len(text) > MAX_CHARS:
        return False
    return all(c.isprintable() for c in text)


def main():
    if not acceptable(LINE):
        sys.exit("line fails the gate: not 1-160 printable chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE or not acceptable(written):
        sys.exit("read-back mismatch: entry.txt is not the line")
    print("wrote %d chars to %s (gate: 1-%d printable chars)"
          % (len(LINE), path, MAX_CHARS))


if __name__ == "__main__":
    main()
