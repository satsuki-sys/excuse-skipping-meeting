#!/usr/bin/env python3
"""Writes a single razor-sharp excuse for skipping a pointless meeting
to /output/entry.txt (the make.fun sandbox output path).

The entry is one original line, written for
"The Funniest Excuse for Skipping a Meeting" (make.fun).
"""

import os

ENTRY = (
    "I can't make it \u2014 I'm trapped in the meeting that decides "
    "whether this meeting should exist, and so far the answer is yes."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
