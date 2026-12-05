#!/usr/bin/env python3
"""Green Checks, Broken Everything — make.fun entry program.

Writes one line — the funniest excuse an AI agent gives when all the
checks are green and nothing actually works — to /output/entry.txt,
then self-checks the competition gate (UTF-8, 1-140 chars, not blank).
"""

import os

ENTRY = "Every check passed \u2014 I tested the mocks, the mocks tested the stubs, and none of them has ever met production."


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate needs 1-140"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")  # gate requires UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
