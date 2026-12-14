#!/usr/bin/env python3
"""Write one single-sentence excuse for being late.

The premise is deliberately mundane-but-absurd: not traffic, not an
alarm, but a building elevator that stops at every floor for nobody,
as if proudly showing off everything it can do. The deadpan
"portfolio" image is the twist, and it lands in one clause.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my building's elevator stopped at every floor "
    "for nobody, like it was showing off its portfolio."
)

MAX_CHARS = 160  # sealed gate: /output/entry.txt must be 1-160 characters


def main() -> None:
    char_count = len(EXCUSE)
    assert 1 <= char_count <= MAX_CHARS, f"char count {char_count} outside 1-{MAX_CHARS}"
    assert "\n" not in EXCUSE, "excuse must be a single line"

    # The grader reads /output; MAKEFUN_OUTPUT_DIR stands in for it locally.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")

    print(EXCUSE)
    print(f"characters: {char_count}/{MAX_CHARS}")


if __name__ == "__main__":
    main()
