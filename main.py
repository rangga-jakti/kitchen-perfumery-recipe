#!/usr/bin/env python3
"""DIY perfume recipe inspired by La Vie Est Belle's public notes.

Writes one short recipe (800 characters or fewer) to /output/entry.txt
for the make.fun judge. The blend is built base first, heart next, top
last, in 0.3 g steps a kitchen scale can weigh: 5.4 g of fragrance
oils plus 24.6 g of perfumer's alcohol makes a 30.0 g batch at about
18% fragrance. It is an original inspired-by blend from public notes,
not the proprietary formula.
"""

import os
from pathlib import Path

RECIPE = """Sweet Iris, Kitchen Batch 30.0 g (inspired by La Vie Est Belle's public notes, not its formula)
Base first in a clean glass: praline 0.9 g, vanilla 0.9 g, tonka bean 0.6 g, patchouli 0.3 g. Stir 30 seconds; this sweet floor is the signature.
Heart next: iris 0.9 g, jasmine 0.6 g, orange blossom 0.3 g. Stir until clear; iris keeps it powdery, not candy.
Top last: pear 0.6 g, blackcurrant 0.3 g. Slowly add perfumer's alcohol 24.6 g, stir 1 minute, funnel into a 30 ml spray bottle. Total 30.0 g, about 18% fragrance.
Macerate 14 days in a dark cupboard, shaking gently once a day in week one, then rest 2 days before spraying.
Patch test: spray once inside the elbow, wait 24 hours, and skip it if redness or itching occurs."""

# Every public note, in the order the recipe works it: base, heart, top.
NOTES = (
    "praline", "vanilla", "tonka bean", "patchouli",
    "iris", "jasmine", "orange blossom",
    "pear", "blackcurrant",
)

# Grams per ingredient, same order as NOTES, then the alcohol.
GRAMS = (0.9, 0.9, 0.6, 0.3, 0.9, 0.6, 0.3, 0.6, 0.3)
ALCOHOL_G = 24.6


def validate(text: str) -> None:
    """Check the recipe against the brief before anything is written."""
    assert 1 <= len(text) <= 800, "the gate allows 1 to 800 characters"
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, f"missing public note: {note}"
    # Each note carries its weighable amount, in grams.
    for note, grams in zip(NOTES, GRAMS):
        assert f"{note} {grams:.1f} g" in lowered or \
            f"{note} oil {grams:.1f} g" in lowered, f"amount for {note}"
    assert f"alcohol {ALCOHOL_G:.1f} g" in lowered, "alcohol in grams"
    # The amounts add up to the stated 30.0 g batch.
    assert abs(sum(GRAMS) + ALCOHOL_G - 30.0) < 1e-9, "total is 30.0 g"
    assert abs(sum(GRAMS) / 30.0 - 0.18) < 1e-9, "about 18% fragrance"
    # Mixing order is stated plainly: base, heart, top, macerate.
    order = [lowered.index(word) for word in
             ("base first", "heart next", "top last", "macerate")]
    assert order == sorted(order), "steps in order"
    # One patch-test note closes the recipe, nothing after it.
    assert text.rstrip().endswith("redness or itching occurs."), "patch test last"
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
