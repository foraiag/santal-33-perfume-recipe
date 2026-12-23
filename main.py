#!/usr/bin/env python3
"""Emit the Santal 33-inspired beginner perfume recipe for make.fun."""

import re
from pathlib import Path

RECIPE = """Santal 33, kitchen-table version (100 g, ~20% eau de parfum)
Weigh on a 0.1 g scale into a clean glass bottle: perfumer's alcohol 80.0 g; sandalwood oil 7.0 g; cedarwood oil 3.0 g; ambroxan 10% in alcohol 3.0 g; iris accord 2.5 g; leather accord 2.0 g; violet accord 1.5 g; papyrus (cypriol) oil 0.5 g; cardamom oil 0.5 g. Total: 100.0 g. Sandalwood leads; iris/violet powder it, leather/papyrus/cedar dry it, cardamom sparks, ambroxan lasts.
1) Add scent ingredients first, heaviest to lightest, swirling after each; buy ambroxan ready-diluted at 10%, never dry powder.
2) Add alcohol, cap tightly, shake 30 seconds until clear.
3) Macerate cool and dark 3 weeks: shake gently daily in week 1, then leave alone. Test on paper, not skin.
4) Coffee-filter into a spray bottle; cure 1 more week (4 weeks total) before wearing.
Safety: patch test first. Spray a small patch inside one elbow, wait 24 hours; do not use if red, itchy or sore. Keep from eyes, flames and children."""
LIMIT = 1000
NOTES = (
    "sandalwood",
    "cardamom",
    "iris",
    "violet",
    "ambrox",
    "leather",
    "papyrus",
    "cedar",
)


def validate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("recipe must not be blank")
    if len(cleaned) > LIMIT:
        raise ValueError(f"{len(cleaned)} characters exceeds the {LIMIT} limit")
    lowered = cleaned.lower()
    for note in NOTES:
        if note not in lowered:
            raise ValueError(f"missing Santal 33 note: {note}")
    for required in ("100.0 g", "macerate", "cure 1 more week", "patch test"):
        if required not in lowered:
            raise ValueError(f"missing required element: {required}")
    amounts = [float(value) for value in re.findall(r"(\d+\.\d+) g", cleaned)]
    # First match is the 0.1 g scale, last restates the total; between
    # them sit the nine ingredient amounts.
    if amounts[-1] != 100.0 or abs(sum(amounts[1:-1]) - 100.0) > 1e-9:
        raise ValueError(f"ingredient grams must sum to 100.0, got {amounts}")
    return cleaned


def destination() -> Path:
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    text = validate(RECIPE)
    target = destination()
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} of {LIMIT} characters -> {target})")


if __name__ == "__main__":
    main()
