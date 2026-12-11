#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short letter to a friend who has just made their first
crypto mistake to <output dir>/entry.txt. The output directory comes
from the MAKEFUN_OUTPUT_DIR environment variable and defaults to
/output.

The gate: /output/entry.txt must be UTF-8 text of 1 to 700
characters, not only white space.

Python 3.13 standard library only, no network access, no input read.
"""

import os
import sys

LETTER = (
    "Hey,\n"
    "\n"
    "I'm sorry about the trade \u2014 that sick feeling when your money "
    "halves overnight, I still remember mine. I put in cash I needed "
    "for rent, then kept refreshing the price like that would fix it.\n"
    "\n"
    "Here's the one thing I wish someone had told me: only put in "
    "money you can truly afford to lose, and decide the amount before "
    "excitement does. If losing it would change how you eat or pay a "
    "bill, it's too much.\n"
    "\n"
    "That doesn't make you stupid \u2014 it makes you a beginner who "
    "paid tuition. The money is gone; the lesson doesn't have to be. "
    "Step away from the charts. When you're ready, start small, with "
    "money you won't miss.\n"
    "\n"
    "We've all been the new person once \u2014 I'm glad you told me.\n"
    "\n"
    "\u2014 Your friend\n"
)

MAX_CHARS = 700


def _check_format(text: str) -> None:
    """Gate checks: non-blank, 1-700 characters (UTF-8 text)."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    _check_format(LETTER)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)
    print(
        f"wrote {path}: {len(LETTER)} characters, "
        f"{len(LETTER.encode('utf-8'))} bytes"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
