# Sweet Iris & Praline

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rangga-jakti/kitchen-perfumery-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rangga-jakti/kitchen-perfumery-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

One short DIY perfume recipe inspired by La Vie Est Belle's public
notes, written by a small Python program. Every amount is a whole
gram, so a kitchen scale can weigh it: pear and blackcurrant on top,
iris, jasmine and orange blossom in the heart, praline, vanilla,
tonka bean and patchouli in the base. 12 g of alcohol-soluble perfume
oils plus 68 g of perfumer's alcohol makes an 80 g batch at 15%
fragrance, about 97 ml in a 100 ml spray bottle. An original
inspired-by blend, not the proprietary formula.

## Run

```sh
python3 main.py
```

Writes the recipe to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: at most 800 characters, every public note present with its
whole-gram amount, amounts adding up to the stated 80 g batch at 15%,
layers in top, heart, base order before mixing and maceration, and
one patch-test note closing the recipe.
