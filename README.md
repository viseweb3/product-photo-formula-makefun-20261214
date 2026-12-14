# The Product Photo Prompt Formula

One reusable fill-in prompt formula, with every photographic decision locked as a slot, plus one filled example — written for a make.fun bounty.

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/viseweb3/product-photo-formula-makefun-20261214/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/viseweb3/product-photo-formula-makefun-20261214/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

## Entry

> Template: Studio product photo of [PRODUCT], [COLOR/FINISH], centered on [BACKGROUND: seamless matte white/pastel], [ANGLE: 45° three-quarter/front/top-down], [LENS: 85mm, f/8], [LIGHTING: large softbox left, white bounce right, soft shadow], [STYLE: clean e-commerce, true color, sharp label, no props/text/hands], square crop, generous margin.
> Example: Studio product photo of a matte sage ceramic mug, centered on a seamless warm-white background, 45° three-quarter angle, 85mm f/8, large softbox left with white bounce right and soft shadow, clean e-commerce style, true color, sharp detail, no props or text, square crop.

## Run

```bash
python3 main.py
```

Writes the entry text exactly, with no trailing newline, to `/output/entry.txt`. The script also asserts the 780-character and under-120-word bounty limits before writing.
