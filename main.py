"""What Your Phone Battery Really Thinks of You: write one line (<=25 words,
1-200 chars) to /output/entry.txt.

Stdlib only, deterministic. The line is a phone battery at 3% delivering its
brutally honest verdict: the owner promised at 9 a.m. to charge it later, and
now it is midnight, 3% left, and "later" has filed for divorce.
The written file is read back and verified to match exactly before exiting 0.

Gate limits enforced here mirror the kit's gate: 1-200 characters, not only
whitespace, at most 25 words, single line.
"""

import os
import sys

LINE = (
    "You promised at 9 a.m. you'd charge me later, and now it's midnight, "
    "I'm at 3%, and later has filed for divorce."
)
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> int:
    if not LINE.strip() or len(LINE) > 200 or len(LINE.split()) > 25:
        return 1
    if "\n" in LINE or "\r" in LINE:
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(OUT_PATH, "r", encoding="utf-8") as fh:
        if fh.read() != LINE:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
