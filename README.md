[![make.fun](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/samidyt/u-ikancesi-one-image-the-cat-is-innocent-12088b7c-makefun/rank.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/samidyt/u-ikancesi-one-image-the-cat-is-innocent-12088b7c-makefun/reward.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

# One Image: The Cat Is Innocent

A make.fun bounty entry: a program that draws one funny picture of a cat
acting perfectly innocent beside unmistakable evidence of its own harmless
mischief.

**The gag:** a perfectly composed orange tabby sits primly — paws neatly
together, wide innocent eyes, a little too calm — wearing a big white
**frosting moustache** (plus a dollop of frosting on one ear and a smear on
one paw), right beside a birthday cake with a chunk bitten out of it and
one candle tipped over. The moustache is the confession; the cake is the
crime scene. No caption needed.

## How it works

`main.py` draws the image procedurally with Pillow only — no network, no
external files, fully deterministic. It renders at 2x supersampling and
downscales to 1024x1024 for smooth edges.

```sh
python3 -P -s main.py   # writes /output/entry.png
```

Output: a 1024x1024 PNG, well under the 1 MiB gate limit.

## Bounty

[One Image: The Cat Is Innocent](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
on [make.fun](https://make.fun) — prizes: 1st $1, 2nd $0.60, 3rd $0.40.
