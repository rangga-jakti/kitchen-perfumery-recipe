# Sweet Iris, Kitchen Batch

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rangga-jakti/kitchen-perfumery-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rangga-jakti/kitchen-perfumery-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

One short DIY perfume recipe inspired by La Vie Est Belle's public
notes, written by a small Python program. The blend is built base
first (praline, vanilla, tonka bean, patchouli), heart next (iris,
jasmine, orange blossom), top last (pear, blackcurrant), in 0.3 g
steps a kitchen scale can weigh: 5.4 g of fragrance oils plus 24.6 g
of perfumer's alcohol makes a 30.0 g batch at about 18% fragrance.
An original inspired-by blend, not the proprietary formula.

## Run

```sh
python3 main.py
```

Writes the recipe to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: at most 800 characters, every public note present with its
amount in grams, amounts adding up to the stated 30.0 g batch, steps
in base, heart, top, macerate order, and one patch-test note closing
the recipe.
