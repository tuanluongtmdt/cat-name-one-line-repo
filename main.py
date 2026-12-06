#!/usr/bin/env python3
"""Entry for make.fun: Your Cat's Name and Why It's Called That: One Line.

Writes the single entry line to /output/entry.txt.
"""

import os

ENTRY = "Miso, because on her first night home she curled up in the warm spot by the stove, smelled faintly of soup, and refused to move ever since — so the soup name stuck."

MAX_LENGTH = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_LENGTH, f"entry must be 1-{MAX_LENGTH} chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
