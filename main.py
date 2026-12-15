#!/usr/bin/env python3
"""DIY perfume recipe inspired by La Vie Est Belle's public notes.

Writes one short recipe (800 characters or fewer) to /output/entry.txt
for the make.fun judge. Every amount is a whole gram, so a kitchen
scale can weigh it: 12 g of alcohol-soluble perfume oils plus 68 g of
perfumer's alcohol makes an 80 g batch at 15% fragrance, about 97 ml
in a 100 ml spray bottle. It is an original inspired-by blend from
public notes, not the proprietary formula.
"""

import os
from pathlib import Path

RECIPE = """Sweet Iris & Praline, 80 g (inspired by La Vie Est Belle's public notes, not its formula)
Whole grams only, weighable on a kitchen scale. Alcohol-soluble perfume oils; tare (zero) after each one into a clean glass.
Top: pear 2 g, blackcurrant 1 g.
Heart: iris 2 g, jasmine 1 g, orange blossom 1 g.
Base: praline 2 g, vanilla 1 g, tonka bean 1 g, patchouli 1 g.
Stir oils 20 seconds: pear sparkle, powdery iris, warm praline. Add perfumer's alcohol 68 g (oils 12 g + alcohol 68 g = 80 g, 15%), stir 1 minute until clear, funnel into a 100 ml spray bottle and cap tightly.
Label the date. Macerate 14 days in a dark cupboard, invert daily in week 1, then leave it alone; spray from day 15.
Patch test: spray once inside your elbow, wait 24 hours, skip it if redness or itching appears."""

# Every public note with its whole-gram amount, top, heart, base.
NOTES = (
    ("pear", 2), ("blackcurrant", 1),
    ("iris", 2), ("jasmine", 1), ("orange blossom", 1),
    ("praline", 2), ("vanilla", 1), ("tonka bean", 1), ("patchouli", 1),
)
ALCOHOL_G = 68


def validate(text: str) -> None:
    """Check the recipe against the brief before anything is written."""
    assert 1 <= len(text) <= 800, "the gate allows 1 to 800 characters"
    lowered = text.lower()
    for note, grams in NOTES:
        assert f"{note} {grams} g" in lowered, f"amount for {note}"
    assert f"alcohol {ALCOHOL_G} g" in lowered, "alcohol in grams"
    # The amounts add up to the stated 80 g batch at 15% fragrance.
    oils = sum(grams for _, grams in NOTES)
    assert oils == 12 and oils + ALCOHOL_G == 80, "total is 80 g"
    assert oils / 80 == 0.15, "15% fragrance"
    # Layers are listed top, heart, base, then mixing and maceration.
    order = [lowered.index(word) for word in
             ("top:", "heart:", "base:", "stir oils", "macerate")]
    assert order == sorted(order), "steps in order"
    # Whole grams only: no decimal amount a kitchen scale cannot weigh.
    assert "whole grams only" in lowered, "whole-gram promise stated"
    for note, grams in NOTES:
        assert f"{note} {grams}.0 g" not in lowered, f"decimal {note}"
    # One patch-test note closes the recipe, nothing after it.
    assert text.rstrip().endswith("redness or itching appears."), \
        "patch test last"
    assert lowered.count("patch test") == 1, "one patch-test note"


def main() -> None:
    validate(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)
    print(f"[{len(RECIPE)} characters]")


if __name__ == "__main__":
    main()
