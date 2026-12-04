#!/usr/bin/env python3
"""The One-Line Laugh-Off — make.fun entry.

Writes one funny line, on any topic, to /output/entry.txt, enforcing
the competition gate (1-200 characters, not only whitespace).

The joke turns on an inversion: the bank, the institution that
normally judges your finances, is now the one checking on your
wellbeing — and that is somehow worse than the overdraft.
"""

import os

LINE = "My bank called to ask if I was okay, and honestly, the fact that my bank is worried about me is the scariest part."

MAX_CHARS = 200


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    )
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the round-trip: what the judge reads must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt content differs from LINE"
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
