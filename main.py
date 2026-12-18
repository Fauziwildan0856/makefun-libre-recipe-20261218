#!/usr/bin/env python3
"""Lavender Over Vanilla — original Libre-inspired perfume recipe entry.

Writes the exact entry text to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output), then reads it back and verifies it:
byte-identical to the intended entry, 1-800 characters, and all ten
Libre notes present (lavender, mandarin, blackcurrant, petitgrain,
orange blossom, jasmine, musk, vanilla, cedar, ambergris).
Standard library only.
"""

import os
import sys

ENTRY = """Lavender Over Vanilla — original Libre-inspired perfume, one 30 g bottle.
TOP: mandarin 0.55 g, blackcurrant 0.25 g, petitgrain 0.30 g, lavender 0.40 g.
HEART: lavender 0.45 g, orange blossom 0.65 g, jasmine 0.35 g.
BASE: musk (synthetic) 0.45 g, vanilla 0.35 g, cedar 0.30 g, ambergris (synthetic ambroxide) 0.20 g.
CARRIER: perfumer's alcohol 25.75 g (30.00 g total, ~14% scent oils).
METHOD: 1) In a 30 ml bottle add base, then heart, then top; swirl 30 seconds. 2) Add alcohol slowly, cap, shake 1 minute. 3) Macerate 14 days in a dark cupboard, shaking daily for 7 days, then rest 2 days. Still sharp? Wait a week; vanilla and musk soften the lavender.
PATCH TEST: dab one drop inside your elbow, wait 24 hours; if it itches or reddens, wash off and do not wear. Avoid flames and eyes."""

NOTES = [
    "lavender",
    "mandarin",
    "blackcurrant",
    "petitgrain",
    "orange blossom",
    "jasmine",
    "musk",
    "vanilla",
    "cedar",
    "ambergris",
]


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()

    assert written == ENTRY, "entry.txt does not match the intended entry"
    assert 1 <= len(written) <= 800, f"entry length {len(written)} outside 1-800"
    lowered = written.lower()
    for note in NOTES:
        assert note in lowered, f"missing note: {note}"
    # Safety note and gram totals are scored criteria; guard them explicitly.
    assert "PATCH TEST:" in written, "missing patch-test safety note"
    assert "30.00 g total" in written, "missing 30.00 g bottle total"
    scent_oils = 0.55 + 0.25 + 0.30 + 0.40 + 0.45 + 0.65 + 0.35 + 0.45 + 0.35 + 0.30 + 0.20
    assert abs(scent_oils + 25.75 - 30.00) < 1e-9, "gram amounts do not total 30.00 g"

    print(f"entry.txt written to {path} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
