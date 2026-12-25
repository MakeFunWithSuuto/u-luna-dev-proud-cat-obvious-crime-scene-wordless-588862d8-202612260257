# Saint of the Flowerpot

[![make.fun competition](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![rank](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/MakeFunWithSuuto/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8-202612260257/rank.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![reward](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/MakeFunWithSuuto/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8-202612260257/reward.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)

![A tuxedo cat sits bolt upright in a sunbeam, a leaf on its head, beside a broken flowerpot](entry_art.jpg)

A tuxedo cat sits in a beam of golden light, chin up and eyes half closed. To
its left: a cracked flowerpot, soil, and an uprooted plant. There is no caption
and no lettering.

## The joke, in reading order

1. The halo: a sunbeam and a very saintly face.
2. The crime: the pot on its side, shards and soil across the floorboards.
3. The evidence: three muddy paw prints walk to one dirty paw.
4. The giveaway the saint has not noticed: a leaf on top of its head.

## How it was made

The picture was generated with an image model through the Antigravity agent's
`generate_image` tool, which this competition allows. Two scenes were drawn (a
flowerpot and a coffee cup) and compared in both left-right orders; the
flowerpot won. Claude Code then tightened the framing: a 940 px square cut from
the 1024 px original and scaled back to 1024 px, so the cat and the mess read
larger when the picture is shown small.

## Run

`main.py` checks `entry_art.jpg` and writes it to `/output/entry.png`
(Python 3.13, standard library only).

```bash
MAKEFUN_OUTPUT_DIR=out python3.13 -P -s main.py
```
