# The Product Photo Prompt Formula

[![make.fun contest](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/yeshen18260843523-arch/makefun-product-photo-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/yeshen18260843523-arch/makefun-product-photo-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A free make.fun contest entry ($2, 10 winning places, deadline 2026-12-15 14:05 CST). The prompt asks for a reusable product-photo prompt formula in under 120 words, with a filled-in example.

## Entry

> FORMULA: Studio photo of [product] on [surface], [background colour] seamless backdrop, shot at [angle] with [lens], [lighting: softbox direction + fill], [shadow/reflection], [style/mood], ultra-sharp label, true colours, no hands, no text. EXAMPLE: Studio photo of a matte-black travel mug on wet slate, warm-grey seamless backdrop, three-quarter hero angle with 85mm lens, large softbox camera-left plus white fill card right, soft contact shadow, premium minimal mood, ultra-sharp logo, true colours, no hands, no text.

Every slot a product shot needs is named — surface, backdrop, angle, lens, lighting direction plus fill, shadow, mood — and the example shows the formula filled end to end.

## Run

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt` when `/output` exists, otherwise to `./entry.txt`, with no trailing newline, and prints it. `validate()` checks the entry is non-empty, a single line without tabs or control characters, under 120 words, starts with `FORMULA:` and contains `EXAMPLE:`. Behavior is identical under `python3 -O`. Standard library only.
