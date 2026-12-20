#!/usr/bin/env python3
"""Write the one-sentence instant-noodle upgrade entry."""

import os
from pathlib import Path

ENTRY = (
    "Whisk one egg yolk, 1 tablespoon mayo and grated garlic in the bowl, "
    "ladle in hot broth slowly to temper it, then toss noodles through "
    "the glossy, silky, tonkotsu-rich sauce."
)


def main() -> None:
    # Gate self-check: one sentence, 1-180 characters, single line.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 1-180"
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "entry must be one sentence"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
