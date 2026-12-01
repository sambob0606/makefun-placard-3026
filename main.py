#!/usr/bin/env python3
"""Placard from 3026 entry.

Writes one museum wall-card sentence about a 2026 household object
to /output/entry.txt. Standard library only, no network access.
"""

import os

PLACARD = (
    "Domestic robot vacuum, moulded plastic, 2026: summoned by "
    "phone from the next room, it patrolled the floors daily, "
    "located every chair leg by striking it, and required manual "
    "rescue whenever it wedged itself beneath the sofa."
)


def main() -> None:
    text = PLACARD.strip()
    assert 1 <= len(text) <= 280, f"placard is {len(text)} chars, must be 1-280"
    assert text.strip(), "placard must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
