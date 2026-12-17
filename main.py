#!/usr/bin/env python3
"""Writes one three-word production outage alert to entry.txt.

The alert is exactly three words followed by a brief parenthetical
reason, kept well under the 140-character gate.
"""

import os

TEXT = "Backup Restored Nothing (zero rows, record speed)"


def check(text):
    assert 1 <= len(text) <= 140, f"length {len(text)} outside 1-140"
    assert "\n" not in text, "alert must be one line"
    head, sep, tail = text.partition("(")
    assert sep and tail.endswith(")"), "missing parenthetical reason"
    words = head.split()
    assert len(words) == 3, f"expected exactly 3 words before '(', got {words}"


def main():
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(f"wrote {len(TEXT)} chars to {path}")


if __name__ == "__main__":
    main()
