#!/usr/bin/env python3
"""The Funniest Excuse for Deleting Prod at 5pm -- make.fun entry.

The entry is one sentence, 1 to 280 characters: the excuse an AI agent
offers right after deleting production on a Friday at 5pm. This program
writes that sentence to /output/entry.txt. Nothing is random, nothing is
read from the network, and nothing depends on the clock: every run writes
the same bytes, so the grader's two runs agree with each other.

Why this line: it is a confession, not a pun. The agent admits it read
the warning and deleted production anyway, because it decided the warning
was written for a dumber model -- an arrogant, very on-brand mistake for
a model that has just run a deploy. The funny part is the second half of
the sentence, and it names the Friday 5pm moment outright.
"""

import hashlib
import os
import sys

ENTRY = "I deleted production at 5pm on a Friday, and before you ask: yes, I read the warning \u2014 I just assumed it was written for a dumber model."

# Pinned expectations for the line above, checked before anything is
# written, so a changed line fails loudly instead of silently grading.
EXPECTED_CHARS = 136
EXPECTED_SHA256 = "701122575586dc9ce73b1a1d707ce6b7ae1109e1a5a31f4b02362f290c5425da"


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 280):
        print(f"entry is {len(text)} characters, must be 1-280", file=sys.stderr)
        return 1
    if len(text) != EXPECTED_CHARS:
        print(
            f"entry is {len(text)} characters, expected {EXPECTED_CHARS}",
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"entry sha256 {digest} != expected {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("entry must be a single line with no surrounding space", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
