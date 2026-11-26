#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes a single original cat voicemail greeting (<=120 chars) to
/output/entry.txt. Deterministic, no network, no randomness.
"""

import os

# The greeting, authored for this competition: a cat's own voice,
# specific to cats (grooming mid-call, ignoring the caller), with the
# punch landing fast when spoken aloud.
LINE = (
    "Hi, you've reached Pickles. I'm licking myself, so leave a "
    "message after the beep. I'll ignore it, obviously."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 120, f"line is {len(text)} chars"
    assert text.strip() == text and text.strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
