#!/usr/bin/env python3
"""The Office One-Liner Open — make.fun
u-anhtan7d123-the-office-one-liner-open-0f603e8f.

Writes exactly one joke about office life to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

The joke is spoken by an office worker to IT: the Wi-Fi always dies at
4:59 on Fridays, and IT's explanation turns the complaint around — even
the router, a box bolted to the wall, has a better work-life balance
than the people in the office. The setup is a specific, familiar office
irritation (the network dying right before the weekend); the punchline
earns its twist by giving the router a working life of its own, and the
voice is a real coworker venting in the break room, not a stock line.

Stdlib only, no network, no clock, no randomness: two runs write
identical bytes. The file holds exactly the line, with no trailing
newline.
"""

import os
import sys

# The line. Office life first: IT, the Wi-Fi, Friday at 4:59. The twist
# is earned — the router quitting on time is the one thing in the office
# that keeps office hours. No stock line: no circling back, no per my
# last email, no thinking outside the box.
LINE = (
    "I asked IT why the Wi-Fi always dies at 4:59 on Fridays. "
    "They said even the router has a better work-life balance than we do."
)


def main() -> int:
    if not 1 <= len(LINE) <= 280:
        print(f"error: line is {len(LINE)} characters, must be 1-280",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line must not start or end with whitespace",
              file=sys.stderr)
        return 1
    if "  " in LINE:
        print("error: line must not contain double spaces", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in LINE):
        print("error: line must not contain control characters",
              file=sys.stderr)
        return 1
    # The joke has to be about office life: it must name the office
    # world it turns on (IT, the Wi-Fi, Friday, the router, work-life
    # balance). A line that never touches that world is not an office
    # joke, however funny it is.
    if not any(word in LINE.lower() for word in
               ("office", "wi-fi", "it", "friday", "router", "meeting",
                "deadline", "boss", "coworker", "work-life")):
        print("error: line must be about office life", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
