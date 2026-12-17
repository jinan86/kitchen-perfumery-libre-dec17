#!/usr/bin/env python3
"""Write an original Libre-inspired kitchen perfume recipe.

The formula makes one 10.00 g bottle: 1.50 g of fragrance materials
split across top, heart and base, plus 8.50 g of perfumer's ethanol.
Lavender appears twice on purpose, bright in the top and softer in
the heart, which is the backbone of the inspired-by idea.
"""

import os
import re
from pathlib import Path

ENTRY = """Lavender Light — an original Libre-inspired blend for one 10 g bottle (use a 0.01 g scale; cosmetic-grade oils/accords).
Top: lavender 0.25 g, mandarin 0.15 g, blackcurrant 0.10 g, petitgrain 0.10 g.
Heart: lavender 0.15 g, orange blossom 0.20 g, jasmine 0.15 g.
Base: musk accord 0.15 g, vanilla 0.10 g, cedar 0.10 g, ambergris accord 0.05 g.
Add perfumer's ethanol 8.50 g (total 10.00 g).
Mix: weigh base, heart, then top into a clean glass spray bottle, add ethanol, cap and shake 30 seconds.
Macerate: keep dark and cool 14 days, shaking daily for the first week; then spray lightly.
Patch test first: dab a little inside your elbow, wait 24 hours, and do not use it if it itches or reddens."""

NOTES = [
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar",
    "ambergris",
]


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 800:
        raise ValueError("entry must be 1-800 characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    lowered = entry.lower()
    for note in NOTES:
        if note not in lowered:
            raise ValueError(f"missing note: {note}")
    for layer in ("top:", "heart:", "base:"):
        if layer not in lowered:
            raise ValueError(f"missing layer: {layer}")
    amounts = [float(a) for a in re.findall(r"(\d+\.\d\d) g", entry)]
    # First match is the 0.01 g scale; then 11 fragrance lines,
    # the ethanol, and the stated total.
    if len(amounts) != 14 or amounts[0] != 0.01:
        raise ValueError("every ingredient needs a gram amount")
    amounts = amounts[1:]
    if abs(sum(amounts[:-1]) - amounts[-1]) > 0.001:
        raise ValueError("gram amounts must add up to the total")
    if abs(amounts[-1] - 10.00) > 0.001:
        raise ValueError("bottle must total 10.00 g")
    if "macerate" not in lowered or "14 days" not in lowered:
        raise ValueError("maceration step required")
    if "patch test" not in lowered or "24 hours" not in lowered:
        raise ValueError("patch-test safety note required")
    if "original" not in lowered or "libre-inspired" not in lowered:
        raise ValueError("must read as an original inspired-by blend")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
