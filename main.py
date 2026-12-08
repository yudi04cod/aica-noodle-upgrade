#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence to /output/entry.txt: the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.

The upgrade: bloom the seasoning in a spoonful of sizzling garlic
oil before the water goes in (a tadka-style bloom). The hot oil
wakes the dried spices, deepens the broth's colour and gives it a
gloss and fragrance no plain boiled packet ever has.

Standard library only. Deterministic: the same sentence every run.
"""

import os

ENTRY = (
    "Bloom the seasoning in a spoonful of sizzling garlic oil before "
    "the water goes in, and the broth turns fragrant, glossy and "
    "brick-red, the packet suddenly tasting slow-cooked."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} characters"
    assert text.strip() == text and text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
