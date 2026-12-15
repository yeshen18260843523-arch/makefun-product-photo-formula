# Sage Mug, Softbox Left: A Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/yeshen18260843523-arch/makefun-product-photo-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/yeshen18260843523-arch/makefun-product-photo-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Two lines do the whole job here: a bracketed formula that pins down
product, backdrop, surface, lighting, camera settings and crop, then a
worked example applying every slot to a matte sage ceramic mug in a calm
Scandinavian e-commerce setup. Swap the bracketed values and the same
skeleton covers the next product on the shelf.

Run it with `python3 main.py`. When an `/output` directory is present the
script writes both lines, with a trailing newline, to `/output/entry.txt`;
otherwise it prints them to standard output. Validation keeps the pair
under the word limit and checks both labels survive.

## Reusing the skeleton

Keep the closing instructions fixed when adapting the formula: the soft
shadow, true color and square crop are what make separate product shots
read as one consistent catalogue. Only the bracketed slots need to change
from item to item.
